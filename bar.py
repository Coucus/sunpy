import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import pearsonr
import matplotlib as mpl
cmap = mpl.cm.get_cmap("viridis", 10)
smap = mpl.cm.get_cmap("spring",10)
amap=mpl.cm.get_cmap("RdBu",10)
tmap=mpl.cm.get_cmap("terrain",10)

sep45=np.array([16,9])
sepall=np.array([22,19])
halonone = np.array([40,7])
import matplotlib.pyplot as plt
import numpy as np

# 定义数据

sepall = np.array([24, 7,14])
halonone = np.array([91,13,27])

# 定义标签
labels = ['Single AR', 'Multiple ARs','Outside of ARs']

# 绘制柱状图
plt.figure(figsize=(10, 6))

# 第一张柱状图


# 第二张柱状图
plt.subplot(1, 2, 1)
plt.bar(labels[0], 100*sepall[0]/45, color=cmap(5),alpha=0.7,facecolor='none',edgecolor=cmap(5),width=0.7)
plt.bar(labels[1], 100*sepall[1]/45, color=cmap(3),alpha=0.7,facecolor='none',edgecolor=cmap(3),width=0.7)
plt.bar(labels[2], 100*sepall[2]/45, color=cmap(1),alpha=0.7,facecolor='none',edgecolor=cmap(1),width=0.7)
plt.ylim(0,100)
plt.text(-0.17,56, '{:.1f}%'.format(100*sepall[0]/45),color=cmap(5),fontsize=13)

plt.text(-0.5 ,101, r'$(a)$',color='black',fontsize=13)
plt.text(0.8,17, '{:.1f}%'.format(100*sepall[1]/45),color=cmap(3),fontsize=13)
plt.text(1.6 ,95, r'$SEP\ (N=45)$',color='black',fontsize=13)
plt.text(1.2 ,90, r'$Single\ AR\ (N=24)$',color=cmap(5),fontsize=13)
plt.text(1.09 ,85, r'$Multiple\ ARs\ (N=7)$',color=cmap(3),fontsize=13)
plt.text(0.85 ,80, r'$Outside\ of\ ARs\ (N=14)$',color=cmap(1),fontsize=13)
plt.text(1.84,33, '{:.1f}%'.format(100*sepall[2]/45),color=cmap(1),fontsize=13)
plt.title('Halo (SEP)')
plt.grid(True,axis='y',linestyle='-',alpha=0.3)
plt.xlabel(' ',fontsize=15)
plt.ylabel('Count Rate [%]',fontsize=13)
plt.tick_params(axis='both', labelsize=13)

# 第三张柱状图
plt.subplot(1, 2, 2)
plt.bar(labels[0], 100*halonone[0]/131, color=cmap(5),alpha=0.7,hatch='//',facecolor='none',edgecolor=cmap(5),width=0.7)
plt.bar(labels[1], 100*halonone[1]/131, color=cmap(3),alpha=0.7,hatch='//',facecolor='none',edgecolor=cmap(3),width=0.7)
plt.bar(labels[2], 100*halonone[2]/131, color=cmap(1),alpha=0.7,hatch='//',facecolor='none',edgecolor=cmap(1),width=0.7)
plt.title('Halo (No SEP)')
plt.ylim(0,100)
plt.text(-0.5,101, r'$(b)$',color='black',fontsize=13)
plt.text(-0.18,72, '{:.1f}%'.format(100*halonone[0]/131),color=cmap(5),fontsize=13)
plt.text(0.82,11, '{:.1f}%'.format(100*halonone[1]/131),color=cmap(3),fontsize=13)
plt.text(1.8,23, '{:.1f}%'.format(100*halonone[2]/131),color=cmap(1),fontsize=13)
plt.text(1.28 ,95, r'$No\ SEP\ (N=131)$',color='black',fontsize=13)
plt.text(1.2 ,90, r'$Single\ AR\ (N=91)$',color=cmap(5),fontsize=13)
plt.text(1.0 ,85, r'$Multiple\ ARs\ (N=13)$',color=cmap(3),fontsize=13)
plt.text(0.85 ,80, r'$Outside\ of\ ARs\ (N=27)$',color=cmap(1),fontsize=13)
plt.xlabel(' ',fontsize=15)
plt.ylabel('Count Rate [%]',fontsize=13)
plt.grid(True,axis='y',linestyle='-',alpha=0.3)
plt.tick_params(axis='both', labelsize=13)

# 调整子图间距
plt.tight_layout()

# 显示图形
plt.show()