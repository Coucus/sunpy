import matplotlib.pyplot as plt
import matplotlib.image as mpimg

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False  # 正确显示负号

# 图片路径列表（替换为你的图片路径）
image_paths = [
    "/Users/duan/Desktop/毕业论文图片/18肝肾染色/1Sham肝.jpg",
"/Users/duan/Desktop/毕业论文图片/18肝肾染色/2BPD肝.jpg",
"/Users/duan/Desktop/毕业论文图片/18肝肾染色/3BSC肝.jpg",
"/Users/duan/Desktop/毕业论文图片/18肝肾染色/4Sham肾皮质.jpg",
"/Users/duan/Desktop/毕业论文图片/18肝肾染色/5BPD肾皮质.jpg",
"/Users/duan/Desktop/毕业论文图片/18肝肾染色/6BSC肾皮质.jpg",
"/Users/duan/Desktop/毕业论文图片/18肝肾染色/7Sham肾髓质.jpg",
"/Users/duan/Desktop/毕业论文图片/18肝肾染色/8BPD肾髓质.jpg",
"/Users/duan/Desktop/毕业论文图片/18肝肾染色/9BSC肾髓质.jpg"
]

# 创建一个3x3的子图布局
fig, axes = plt.subplots(3, 3, figsize=(20, 20))  # figsize可以根据需要调整

titles = ["Sham", "BPD+PBS", "BPD+BSCs", " ", " ", " ", "", " ", " "]
ylabels = ["肝脏", "", "","肾皮质", " ", " ", "肾髓质", " ", " "]  # 为第一列的子图设置 ylabel

# 遍历图片路径并加载图片
for i, ax in enumerate(axes.flatten()):
    img = mpimg.imread(image_paths[i])  # 加载图片
    ax.imshow(img)  # 显示图片
    ax.set_title(titles[i], fontsize=30)  # 设置子图标题
    ax.text(-800,800,ylabels[i], fontsize=30)
    ax.axis('off')  # 关闭坐标轴


# 调整子图间距
plt.subplots_adjust(left=0.2, right=0.9, top=0.8, bottom=0.4, wspace=0.1, hspace=0.1)

# 显示整个布局
plt.show()