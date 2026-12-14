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
        'title': '开学第三周，随便写写',
        'owner': mina,
        'text': (
            '深圳的九月还是热得离谱，风从海边吹过来，带着一股子潮湿的味道，'
            '说实话我到现在都没太适应。\n\n'
            '这周把人工智能导论的作业环境从头到尾又折腾了一遍，Python、Git、Overleaf，'
            '一套流程搞下来，人差点没绷住，但回头想想，能把工具用顺手本身就是门课，'
            '很多东西看着唬人，拆开了也就是装依赖、写代码、提交、完事，没啥神秘的。\n\n'
            '也没什么正经结论，就是记一笔，免得下次又因为忘了写 README 被自己骂，'
            '然后再骂一遍自己为什么又忘了。先这样，想到啥再说啥。'
        ),
    },
    {
        'title': '关于"先做完"这件事，我的一点歪理',
        'owner': mina,
        'text': (
            '我以前老觉得，得先把事情想得特别透、特别清楚，才配动手，'
            '结果就是想来想去，啥也没干，天还黑了。\n\n'
            '后来慢慢发现，清楚根本不是想出来的，是做出来的。'
            '就拿这个破博客来说吧，一开始脑子里啥都没有，先整个首页，'
            '再塞两篇文章，然后加个登录和权限，搞着搞着，样子自己就出来了，'
            '比坐那儿规划一下午管用多了。\n\n'
            '所以这篇也没啥大道理，就是想跟自己念叨一句：别老想着憋大招，'
            '先做完，再做好，做着做着说不定就挺像样了，啥的。'
        ),
    },
]
for p in posts:
    BlogPost.objects.get_or_create(title=p['title'], defaults={'owner': p['owner'], 'text': p['text']})

print('users:', list(User.objects.values_list('username', flat=True)))
print('posts:', list(BlogPost.objects.values_list('title', 'owner__username')))
