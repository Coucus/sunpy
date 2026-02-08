import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import matplotlib as mpl
cmap = mpl.colormaps["viridis"].resampled(10)
# 设置中文字体
plt.rcParams['font.sans-serif'] = ['Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False  # 正确显示负号

# 图片路径列表（替换为你的图片路径）
image_paths = [

"/Users/duan/Desktop/新建文件夹 (3)/1.jpg",
"/Users/duan/Desktop/新建文件夹 (3)/2.jpg",
"/Users/duan/Desktop/新建文件夹 (3)/3.jpg",
]

# 创建一个3x3的子图布局
fig, axes = plt.subplots(1,3, figsize=(15, 10))  # figsize可以根据需要调整

titles = [" ", " "," "]
ylabels = ["A","B","C",]  # 为第一列的子图设置 ylabel

# 遍历图片路径并加载图片
for i, ax in enumerate(axes.flatten()):
    img = mpimg.imread(image_paths[i])  # 加载图片
    ax.imshow(img)  # 显示图片
    ax.text(-100,-30,ylabels[i], fontsize=40)
    ax.set_title(titles[i], fontsize=40)
    ax.axis('off')  # 关闭坐标轴


# 调整子图间距
plt.subplots_adjust(left=0.04, right=1, top=0.9, bottom=0.1, wspace=0.2, hspace=0.3)

# 显示整个布局
plt.show()