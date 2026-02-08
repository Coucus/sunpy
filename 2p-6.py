import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import matplotlib as mpl

# 解决弃用警告
cmap = mpl.colormaps["viridis"].resampled(10)
# 1. 读数据
df = pd.read_excel('/Users/duan/Desktop/数据/HCSEPDB.xlsx')
df['SF'] = pd.to_numeric(df['SF'], errors='coerce')
df['log_dur'] = np.log10(df['Dur'])
df['log_EF'] = np.log10(df['EF'])

mask_no = df['SEP'] == 'N'
mask_yes = df['SEP'] != 'N'
mask_single=df['ARtype']==1
mask_multiple=df['ARtype']==2
mask_outside=df['ARtype']==3
g = sns.JointGrid(height=4,ratio=4,xlim=(-0.2, 3), ylim=(-2, 2.2))
g.fig.set_size_inches(15, 8)
x_sep, y_sep = df[mask_yes][mask_multiple]['log_dur'], df[mask_yes][mask_multiple]['log_EF']
x_no, y_no = df[mask_no][mask_multiple]['log_dur'], df[mask_no][mask_multiple]['log_EF']
sns.scatterplot(x=x_sep, y=y_sep,c=cmap(1),s=300,marker='x', linewidth=3, ax=g.ax_joint, label='SEP')
sns.scatterplot(x=x_no, y=y_no,c=cmap(5),s=150,marker='x',linewidth=3, ax=g.ax_joint,label='non-SEP')
sns.kdeplot(x=x_sep, fill=True, linewidth=2, ax=g.ax_marg_x, color=cmap(1))
sns.kdeplot(x=x_no, fill=True, linewidth=2, ax=g.ax_marg_x, color=cmap(5))
sns.kdeplot(y=y_sep, fill=True,linewidth=2, ax=g.ax_marg_y,color=cmap(1))
sns.kdeplot(y=y_no, linewidth=2, fill=True,ax=g.ax_marg_y,color=cmap(5))
g.ax_joint.set_xticks([0,1,2,3,4])
g.ax_joint.set_xticklabels(['$10^{0}$','$10^{1}$','$10^{2}$','$10^{3}$','$10^{4}$'])
g.ax_joint.set_yticks([-1,0,1,2])
g.ax_joint.set_yticklabels(['$10^{-1}$','$10^{0}$','$10^{1}$','$10^{2}$'])
g.ax_joint.tick_params(axis='both', labelsize=20)
g.ax_joint.grid(True, alpha=0.3)
g.ax_joint.legend(fontsize=15)
g.ax_joint.set_xlabel('Duration (Min)',fontsize=20)
g.ax_joint.set_ylabel('End frequency (MHz)',fontsize=20)

plt.show()

