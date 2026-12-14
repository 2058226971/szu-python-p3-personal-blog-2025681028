import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Blog.settings')
django.setup()

from django.contrib.auth.models import User
from blogs.models import BlogPost

users = {
    'Mina': 'BlogDemo@2026',
    'Kai': 'BlogDemo@2026',
}
for name, pwd in users.items():
    user, created = User.objects.get_or_create(username=name)
    user.set_password(pwd)
    user.is_staff = True
    user.save()

admin, _ = User.objects.get_or_create(username='admin')
admin.set_password('AdminBlog@2026')
admin.is_staff = True
admin.is_superuser = True
admin.save()

mina = User.objects.get(username='Mina')
posts = [
    {
        'title': '写在开学第三周',
        'owner': mina,
        'text': (
            '深圳的九月还是热的，风里带着一点海的味道。\n\n'
            '这周把人工智能导论的作业环境重新搭了一遍，Python、Git、Overleaf，'
            '一套流程走下来，忽然觉得"把工具用顺手"本身就是一门课。'
            '很多事情看着复杂，拆成一步一步，也就是 Installing、Coding、Committing 而已。\n\n'
            '记在这里，免得下次又因为忘记写 README 被自己骂。'
        ),
    },
    {
        'title': '关于"把事情做完"这件小事',
        'owner': mina,
        'text': (
            '我以前总觉得，要先想得特别清楚，才配动手。后来发现，清楚是想不出来的，'
            '是做出来的。\n\n'
            '一个博客也是这样：先有首页，再有文章，然后才有登录和权限。'
            '每一块补上了，整体的样子自己就浮出来了。\n\n'
            '所以这篇没什么大道理，就是提醒自己——先做完，再做好。'
        ),
    },
]
for p in posts:
    BlogPost.objects.get_or_create(title=p['title'], defaults={'owner': p['owner'], 'text': p['text']})

print('users:', list(User.objects.values_list('username', flat=True)))
print('posts:', list(BlogPost.objects.values_list('title', 'owner__username')))
