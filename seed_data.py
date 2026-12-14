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
        'title': '深圳的九月，风是温的',
        'owner': mina,
        'text': (
            '深圳的九月，风是温的。\n\n'
            '从海边吹过来，带着一点潮，一点热，还有一点说不清的、不属于任何人的味道。'
            '我常常在想，一座城市要有多温柔，才会让一个刚来的人，觉得风都认识自己。\n\n'
            '这段时间，我把人工智能导论的环境拆了又装，装了又拆。'
            'Python、Git、Overleaf，一个一个装进去，又一个一个跑起来。'
            '屏幕亮到很晚，代码报错，改好，再报错，再改好。'
            '没有人鼓掌，也没有人看见，但那种把一件事慢慢理顺的感觉，'
            '像夜里一个人走长长的路，路灯一盏接一盏，替你把前方照亮。\n\n'
            '其实我们大多数人，都是这样过来的。'
            '没有什么惊天动地，只是把眼前的一小步，走稳，再走稳。\n\n'
            '把工具用顺手，把日子过顺手，把日子里的那点慌张，慢慢过成从容。'
            '这大概就是成长吧——不声不响，却从未停下。\n\n'
            '写下来，是为了某天回头看的时候，能记得：'
            '曾有一个九月，我认真地和这座城市，和这门课，和那个笨拙又倔强的自己，好好相处过。'
        ),
    },
    {
        'title': '有些清楚，是做出来的',
        'owner': mina,
        'text': (
            '我从前总以为，要想得特别清楚，才配开始。\n\n'
            '结果想来想去，天都黑了，脚还停在原地。'
            '后来才慢慢懂了：清楚从来不是想出来的，是做出来的。\n\n'
            '就像这个博客。最开始脑子里什么都没有，'
            '先有了一个首页，再塞进两篇文章，然后加登录，加权限，'
            '加一道"你只能改你自己的"的规矩。一点一点，它自己就长出了模样。'
            '比坐在那里规划一整个下午，管用太多了。\n\n'
            '很多事都是这样。总觉得要准备好，要万无一失，要等一个最好的时机。'
            '可最好的时机，往往就是现在——你愿意动手的这一刻。\n\n'
            '所以这篇也没什么大道理，只是一句想说给自己听的话：'
            '别总想着憋一个大招。先做完，再做好。'
            '做着做着，路就出来了；走着走着，人也就到了。\n\n'
            '愿我们都能在犹豫的时候，先迈出那一步。'
            '毕竟，所有的全世界，都是从一个小小的路过开始的。'
        ),
    },
]
for p in posts:
    BlogPost.objects.get_or_create(title=p['title'], defaults={'owner': p['owner'], 'text': p['text']})

print('users:', list(User.objects.values_list('username', flat=True)))
print('posts:', list(BlogPost.objects.values_list('title', 'owner__username')))
