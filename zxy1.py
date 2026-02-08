import matplotlib.pyplot as plt
import matplotlib.image as mpimg

# 设置中文字体
'''plt.rcParams['font.sans-serif'] = ['Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False  # 正确显示负号

# 图片路径列表
image_paths = [
"/Users/duan/Desktop/Outside.png",
"/Users/duan/Desktop/Outside.png",
"/Users/duan/Desktop/Outside.png",
"/Users/duan/Desktop/毕业论文图片/14细胞培养/12d.jpg",
"/Users/duan/Desktop/毕业论文图片/14细胞培养/18d.jpg",
]


# 创建一个图形
fig = plt.figure(figsize=(40, 40),dpi=300)

# 第一行两张图并列
ax1 = fig.add_axes([0.1, 0.7, 0.27, 0.27])  # [left, bottom, width, height]
ax2 = fig.add_axes([0.4, 0.7, 0.27, 0.27])
# 第二行一张图居中
ax3 = fig.add_axes([0.1, 0.45, 0.27, 0.27])
ax4 = fig.add_axes([0.4, 0.45, 0.27, 0.27])
ax5 = fig.add_axes([0.25, 0.2, 0.27, 0.27])



# 加载并显示图片
img1 = mpimg.imread(image_paths[0])
img2 = mpimg.imread(image_paths[1])
img3 = mpimg.imread(image_paths[2])
img4 = mpimg.imread(image_paths[3])
img5 = mpimg.imread(image_paths[4])




ax1.imshow(img1)
#ax1.set_title("DAPI", fontsize=100)
ax1.text(1000, 1900, "24h", fontsize=80)

ax1.axis('off')

ax2.imshow(img2)
ax2.text(1000, 1800, "5d", fontsize=80)
#ax2.set_title("spc", fontsize=100)
ax2.axis('off')

ax3.imshow(img3)
#ax3.set_title("merge", fontsize=100)
ax3.text(1000, 1900, "7d", fontsize=80)
#ax3.set_title("12d", fontsize=35)
ax3.axis('off')

ax4.imshow(img4)
ax4.axis('off')
ax4.text(1000, 1900,"12d",fontsize=80)

ax5.imshow(img5)
ax5.text(1000, 1900,"18d",fontsize=80)
ax5.axis('off')




# 显示图形
plt.show()'''
import matplotlib.pyplot as plt
import pandas as pd
import matplotlib as mpl
import numpy as np

# ---- 1. 数据 ----------------------------------------------------------
labels = ['No-SEP', 'SEP']
typeII = [86, 42]          # 有 II 型
total  = [131, 45]         # 总事件

df = pd.DataFrame({'Category': labels,
                   'Type II': typeII,
                   'Total': total})

# ---- 2. 画布 ----------------------------------------------------------
fig, ax = plt.subplots(figsize=(5, 4))
x = np.arange(len(labels))          # 中心刻度
width = 0.35                        # 柱宽

# 颜色（从 viridis 10 级里取）
cmap = mpl.colormaps["terrain"].resampled(10)
col_typeII = cmap(1)      # 偏绿
col_total  = cmap(5)      # 偏黄

# ---- 3. 画柱 ----------------------------------------------------------
bar1 = ax.bar(x - width/2, df['Type II'], width,
              label='Type II', edgecolor=col_typeII, facecolor='none', linewidth=1.8)
bar2 = ax.bar(x + width/2, df['Total'],  width,
              label='Total',   edgecolor=col_total,  facecolor='none', linewidth=1.8)

# ---- 4. 标注 ----------------------------------------------------------
for bars in (bar1, bar2):
    for b in bars:
        h = b.get_height()
        ax.text(b.get_x() + b.get_width()/2, h + (2 if h>=0 else -8),
                f'{int(h)}', ha='center', va='bottom' if h>=0 else 'top', fontsize=9)

# ---- 5. 坐标轴 --------------------------------------------------------
ax.set_ylabel('Number of events', fontsize=12)
ax.set_title('Events with Type II radio bursts', fontsize=13, pad=10)
ax.set_xticks(x)
ax.set_xticklabels(labels)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.legend(frameon=False, loc='upper right')

# ---- 6. 输出 ----------------------------------------------------------
plt.grid(axis='y', alpha=0.3)
plt.show()