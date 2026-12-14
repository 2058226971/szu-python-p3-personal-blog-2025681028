from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import BlogPost
from .forms import NewPostForm, EditPostForm


class ModelTests(TestCase):
    def setUp(self):
        self.mina = User.objects.create_user(username='Mina', password='pass12345')
        self.post = BlogPost.objects.create(title='原始标题', text='原始正文', owner=self.mina)

    def test_fields_and_owner_persist(self):
        p = BlogPost.objects.get(id=self.post.id)
        self.assertEqual(p.title, '原始标题')
        self.assertEqual(p.text, '原始正文')
        self.assertEqual(p.owner, self.mina)
        self.assertIsNotNone(p.date_added)

    def test_str(self):
        self.assertEqual(str(self.post), '原始标题')


class FormTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='u', password='pass12345')

    def test_new_form_valid(self):
        form = NewPostForm(data={'title': '标题', 'text': '正文'})
        self.assertTrue(form.is_valid(), form.errors)

    def test_new_form_requires_title(self):
        form = NewPostForm(data={'title': '', 'text': '正文'})
        self.assertFalse(form.is_valid())

    def test_edit_form_valid(self):
        post = BlogPost.objects.create(title='T', text='X', owner=self.user)
        form = EditPostForm(data={'title': '新标题', 'text': '新正文'}, instance=post)
        self.assertTrue(form.is_valid(), form.errors)
        form.save()
        post.refresh_from_db()
        self.assertEqual(post.title, '新标题')


class AccessRuleTests(TestCase):
    def setUp(self):
        self.mina = User.objects.create_user(username='Mina', password='pass12345')
        self.kai = User.objects.create_user(username='Kai', password='pass12345')
        self.post = BlogPost.objects.create(title='Mina的文章', text='正文', owner=self.mina)

    def test_guest_can_read_home_and_post(self):
        self.assertContains(self.client.get(reverse('home')), 'Mina的文章')
        self.assertEqual(self.client.get(reverse('post_detail', args=[self.post.id])).status_code, 200)

    def test_guest_cannot_add_post(self):
        resp = self.client.get(reverse('post_new'))
        self.assertEqual(resp.status_code, 302)
        self.assertIn('login', resp.url)

    def test_guest_cannot_edit_post(self):
        resp = self.client.get(reverse('post_edit', args=[self.post.id]))
        self.assertEqual(resp.status_code, 302)

    def test_owner_can_publish_and_edit(self):
        self.client.login(username='Mina', password='pass12345')
        resp = self.client.post(reverse('post_new'), {'title': '新文章', 'text': '新正文'})
        self.assertEqual(resp.status_code, 302)
        new = BlogPost.objects.get(title='新文章')
        self.assertEqual(new.owner, self.mina)
        resp = self.client.post(reverse('post_edit', args=[self.post.id]), {'title': '改过的标题', 'text': '正文'})
        self.assertEqual(resp.status_code, 302)
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, '改过的标题')

    def test_other_user_cannot_edit(self):
        self.client.login(username='Kai', password='pass12345')
        resp = self.client.get(reverse('post_edit', args=[self.post.id]))
        self.assertEqual(resp.status_code, 403)
        resp = self.client.post(reverse('post_edit', args=[self.post.id]), {'title': '篡改', 'text': 'x'})
        self.assertEqual(resp.status_code, 403)
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, 'Mina的文章')

    def test_login_flow(self):
        resp = self.client.post(reverse('login'), {'username': 'Mina', 'password': 'pass12345'})
        self.assertEqual(resp.status_code, 302)
        resp = self.client.post(reverse('login'), {'username': 'Mina', 'password': 'wrong'})
        self.assertEqual(resp.status_code, 200)

    def test_register_page(self):
        self.assertEqual(self.client.get(reverse('register')).status_code, 200)

    def test_register_creates_user_and_logs_in(self):
        resp = self.client.post(reverse('register'), {
            'username': 'newuser', 'password1': 'Str0ngPass!x', 'password2': 'Str0ngPass!x',
        })
        self.assertEqual(resp.status_code, 302)
        self.assertTrue(User.objects.filter(username='newuser').exists())
        self.assertEqual(int(self.client.session['_auth_user_id']), User.objects.get(username='newuser').id)
