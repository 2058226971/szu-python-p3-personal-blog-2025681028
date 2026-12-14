# 个人博客（Django）

Python 程序设计课程项目三：基于 Django 的个人博客网站。

## 功能

- 公开首页：访客无需登录即可浏览作者自我介绍与全部文章
- 文章详情：按日期展示，正文易读
- 发布文章：登录用户通过 New post 表单发布，作者自动绑定当前用户
- 编辑文章：作者可加载并修改自己的文章
- 权限控制：游客只读，登录用户只能改自己的文章，非作者修改返回 403
- 用户认证：注册 / 登录 / 退出（注册后自动登录）

## 本地运行

```bash
pip install -r requirements.txt
python manage.py migrate
python seed_data.py          # 初始化演示账号与两篇初始文章
python manage.py runserver
```

浏览器打开 http://127.0.0.1:8000/

后台管理地址：http://127.0.0.1:8000/admin/（用 admin 账号登录，可在后台新增文章）

`seed_data.py` 会创建三个账号（Mina / Kai / admin）与两篇初始文章。重复运行不会重复建数据。
若想完全按纸面要求用超级用户在后台建文章：登录 admin 后台后，在 Blogs → Blog posts 处新增即可。

## 演示账号

| 账号 | 密码 | 说明 |
|------|------|------|
| Mina | BlogDemo@2026 | 文章作者，可发布与编辑自己的文章 |
| Kai  | BlogDemo@2026 | 另一账号，尝试编辑 Mina 的文章会被拒绝 |
| admin | AdminBlog@2026 | 超级用户，可进入 Django 后台 |

注册入口：`/register/`，任何访客可自助创建账号。

## 运行测试

```bash
python manage.py test blogs
```

13 个自动化测试覆盖模型、表单、注册与登录、权限规则，全部通过。

## 目录结构

```
Blog/            项目配置（settings / urls）
blogs/           应用（models / forms / views / urls / tests）
templates/blogs/ 页面模板
static/css/      样式
evidence/        真实浏览器采集的运行截图
report/          实验报告 LaTeX 源码与 PDF
seed_data.py     演示数据初始化脚本
capture_evidence.py  截图采集脚本
update_posts.py      文章风格更新脚本
make_figures.py  架构图生成脚本
```

## 技术栈

Python 3.13 · Django 6.1 · SQLite · Bootstrap-free 手写 CSS
实验报告使用深圳大学 LaTeX 模板，需 XeLaTeX 编译（Overleaf 直接用 `report/main.tex`）。
