import matplotlib.pyplot as plt
import matplotlib.image as mpimg

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False  # 正确显示负号

# 图片路径列表
image_paths = [

"/Users/duan/Desktop/23he血管/1BPD+PBS.jpg",
"/Users/duan/Desktop/22he染色/3.jpg",
"/Users/duan/Desktop/23he血管/2BPD+BSCs.jpg",]


# 创建一个图形
fig = plt.figure(figsize=(15, 15))

# 第一行两张图并列
ax1 = fig.add_axes([0.1, 0.5, 0.4, 0.4])  # [left, bottom, width, height]
ax2 = fig.add_axes([0.35, 0.1, 0.4, 0.4])
# 第二行一张图居中
ax3 = fig.add_axes([0.55, 0.5, 0.4, 0.4])





# 加载并显示图片
img1 = mpimg.imread(image_paths[0])
img2 = mpimg.imread(image_paths[1])
img3 = mpimg.imread(image_paths[2])






ax1.imshow(img1)
ax1.set_title("BPD+PBS", fontsize=35)
ax1.text(0.01 ,1.05, r'A',transform=ax1.transAxes,color='black',fontsize=35)

#ax1.text(1000, 1900, "24h", fontsize=80)

ax1.axis('off')

ax2.imshow(img2)
ax2.text(0.06 ,1, r'C',transform=ax2.transAxes,color='black',fontsize=35)
#ax2.text(1000, 1800, "5d", fontsize=80)
#ax2.set_title("spc", fontsize=35)
ax2.axis('off')

ax3.imshow(img3)
#ax3.set_title("merge", fontsize=100)
#ax3.text(1000, 1900, "7d", fontsize=80)
ax3.text(0.01 ,1.05, r'B',transform=ax3.transAxes,color='black',fontsize=35)
ax3.set_title("BPD+BSCs", fontsize=35)
ax3.axis('off')






# 显示图形
plt.show()