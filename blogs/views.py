from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render

from .forms import EditPostForm, NewPostForm
from .models import BlogPost


def home(request):
    posts = BlogPost.objects.select_related('owner').all()
    return render(request, 'blogs/home.html', {'posts': posts})


def post_detail(request, post_id):
    post = get_object_or_404(BlogPost, id=post_id)
    return render(request, 'blogs/post_detail.html', {'post': post})


@login_required
def post_new(request):
    if request.method == 'POST':
        form = NewPostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.owner = request.user
            post.save()
            messages.success(request, '文章已发布。')
            return redirect('post_detail', post_id=post.id)
    else:
        form = NewPostForm()
    return render(request, 'blogs/post_edit.html', {'form': form, 'mode': 'new'})


@login_required
def post_edit(request, post_id):
    post = get_object_or_404(BlogPost, id=post_id)

    if request.user != post.owner:
        return render(request, 'blogs/forbidden.html', {'post': post}, status=403)

    if request.method == 'POST':
        form = EditPostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, '修改已保存。')
            return redirect('post_detail', post_id=post.id)
    else:
        form = EditPostForm(instance=post)
    return render(request, 'blogs/post_edit.html', {'form': form, 'mode': 'edit', 'post': post})


def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'欢迎回来，{user.username}。')
            return redirect(request.GET.get('next') or 'home')
        messages.error(request, '用户名或密码错误。')
    return render(request, 'blogs/login.html')


def user_register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'注册成功，欢迎 {user.username}。')
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'blogs/register.html', {'form': form})


def user_logout(request):
    logout(request)
    messages.info(request, '你已退出登录。')
    return redirect('home')
