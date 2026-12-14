import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'report', 'figs')
os.makedirs(OUT, exist_ok=True)

plt.rcParams['font.sans-serif'] = ['Noto Sans SC', 'Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

INK = '#1a1a1a'
SOFT = '#4a4a4a'
ACCENT = '#b3542e'
LINE = '#d8d4cc'
PAPER = '#ffffff'
BG = '#faf9f6'


def box(ax, x, y, w, h, title, sub='', fc=PAPER, ec=LINE, tc=INK):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.02,rounding_size=0.12',
                                linewidth=1.2, edgecolor=ec, facecolor=fc, zorder=2))
    if sub:
        ax.text(x + w/2, y + h*0.62, title, ha='center', va='center', fontsize=12, fontweight='bold', color=tc, zorder=3)
        ax.text(x + w/2, y + h*0.30, sub, ha='center', va='center', fontsize=9.5, color=SOFT, zorder=3)
    else:
        ax.text(x + w/2, y + h/2, title, ha='center', va='center', fontsize=12, fontweight='bold', color=tc, zorder=3)


def arrow(ax, x1, y1, x2, y2, color=SOFT, style='-', rad=0.0):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle='->', mutation_scale=14,
                                 linewidth=1.4, color=color, linestyle=style,
                                 connectionstyle=f'arc3,rad={rad}', zorder=1))


# ---- Figure 1: system architecture ----
fig, ax = plt.subplots(figsize=(10.5, 5.6), dpi=200)
ax.set_xlim(0, 12); ax.set_ylim(0, 7); ax.axis('off')
fig.patch.set_facecolor(BG); ax.set_facecolor(BG)

ax.text(6, 6.7, '系统架构与页面流程', ha='center', fontsize=17, fontweight='bold', color=INK)

box(ax, 0.4, 4.7, 3.1, 1.1, '访客 / 浏览器', '无需登录，只读', fc='#f3e7df', ec=ACCENT, tc=ACCENT)
box(ax, 4.45, 4.7, 3.1, 1.1, 'Django 视图层', 'Blog/blogs/views.py', fc='#eef1f4', ec='#7d8a99')
box(ax, 8.5, 4.7, 3.1, 1.1, '数据模型 BlogPost', 'title / text / date / owner', fc='#eef1f4', ec='#7d8a99')

box(ax, 0.4, 2.4, 3.1, 1.1, '登录用户', '发布 / 编辑', fc='#f3e7df', ec=ACCENT, tc=ACCENT)
box(ax, 4.45, 2.4, 3.1, 1.1, '权限校验', 'request.user == post.owner', fc='#eef1f4', ec='#7d8a99')
box(ax, 8.5, 2.4, 3.1, 1.1, 'SQLite 数据库', '持久化存储', fc='#eef1f4', ec='#7d8a99')

arrow(ax, 3.5, 5.25, 4.45, 5.25)
arrow(ax, 7.55, 5.25, 8.5, 5.25)
arrow(ax, 3.5, 2.95, 4.45, 2.95)
arrow(ax, 7.55, 2.95, 8.5, 2.95)
arrow(ax, 6.0, 4.7, 6.0, 3.5, color=ACCENT, style='--')
arrow(ax, 10.05, 4.7, 10.05, 3.5, color=ACCENT, style='--')

box(ax, 4.45, 0.5, 3.1, 1.0, '首页 / 详情页', '公开可读', fc=PAPER)
box(ax, 0.4, 0.5, 3.1, 1.0, '403 拒绝页', '非作者不可改', fc='#fbece6', ec=ACCENT, tc=ACCENT)
box(ax, 8.5, 0.5, 3.1, 1.0, 'New / Edit 表单', 'ModelForm', fc=PAPER)
arrow(ax, 4.45, 1.0, 3.5, 1.0, color=ACCENT)
arrow(ax, 7.55, 1.0, 8.5, 1.0, color=ACCENT)

plt.tight_layout()
fig.savefig(os.path.join(OUT, '00_architecture.png'), bbox_inches='tight', facecolor=BG)
plt.close(fig)

# ---- Figure 2: ER diagram ----
fig, ax = plt.subplots(figsize=(9, 4.2), dpi=200)
ax.set_xlim(0, 12); ax.set_ylim(0, 5); ax.axis('off')
fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
ax.text(6, 4.7, 'BlogPost 数据模型', ha='center', fontsize=17, fontweight='bold', color=INK)

ax.add_patch(FancyBboxPatch((3.7, 0.8), 4.6, 3.4, boxstyle='round,pad=0.02,rounding_size=0.12',
                            linewidth=1.3, edgecolor=ACCENT, facecolor=PAPER, zorder=2))
ax.text(6, 3.85, 'BlogPost', ha='center', fontsize=13, fontweight='bold', color=ACCENT)
rows = [
    ('id', 'BigAutoField · 主键'),
    ('title', 'CharField(200) · 标题'),
    ('text', 'TextField · 正文'),
    ('date_added', 'DateTimeField · 创建时间'),
    ('owner', 'ForeignKey(User) · 作者'),
]
for i, (k, v) in enumerate(rows):
    y = 3.35 - i*0.5
    ax.text(4.1, y, k, ha='left', fontsize=10.5, fontweight='bold', color=INK)
    ax.text(6.0, y, v, ha='left', fontsize=10, color=SOFT)
    if i < len(rows)-1:
        ax.plot([4.0, 8.0], [y-0.25, y-0.25], color=LINE, linewidth=0.8)

plt.tight_layout()
fig.savefig(os.path.join(OUT, '00_model.png'), bbox_inches='tight', facecolor=BG)
plt.close(fig)

print('figures done:', os.listdir(OUT))
