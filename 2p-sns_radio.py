import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import matplotlib as mpl

# 解决弃用警告
cmap = mpl.colormaps["viridis"].resampled(10)
# 1. 读数据
'''df = pd.read_excel('/Users/duan/Desktop/数据/HCSEPDB.xlsx')
df['SF'] = pd.to_numeric(df['SF'], errors='coerce')
df['log_dur'] = np.log10(df['Dur'])
df['log_EF'] = np.log10(df['EF'])

mask_no = df['SEP'] == 'N'
mask_yes = df['SEP'] != 'N'
fig=plt.figure(figsize=(10, 10))
ax1=fig.add_subplot(1, 3, 1)
ax2=fig.add_subplot(1, 3, 2)
ax3=fig.add_subplot(1, 3, 3)'''
'''g = sns.JointGrid(height=4,ratio=4,xlim=(-0.2, 3), ylim=(-2, 2.2))
g.fig.set_size_inches(10, 10)
x_sep, y_sep = df[mask_yes]['log_dur'], df[mask_yes]['log_EF']
x_no, y_no = df[mask_no]['log_dur'], df[mask_no]['log_EF']
sns.scatterplot(x=x_sep, y=y_sep, fc="none",ec=cmap(1),s=300, linewidth=3, ax=g.ax_joint, label='SEP')
sns.scatterplot(x=x_no, y=y_no, fc="none",ec=cmap(5),s=150, linewidth=3, ax=g.ax_joint,label='non-SEP')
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
g.ax_joint.set_ylabel('End frequency (MHz)',fontsize=20)'''
import numpy as np
from scipy.optimize import minimize
import matplotlib.pyplot as plt
import pandas as pd
import matplotlib as mpl
cmap = mpl.cm.get_cmap("viridis", 10)
smap = mpl.cm.get_cmap("spring",10)
amap=mpl.cm.get_cmap("RdBu",10)
tmap=mpl.cm.get_cmap("terrain",10)
file = '/Users/duan/Desktop/数据/HCSEPDB.xlsx'
df = pd.read_excel(file, sheet_name=0)
mask_radio=df['SF']!='no'
mask_no = df['SEP'] == 'N'
mask_yes = df['SEP'] != 'N'
fig=plt.figure(figsize=(14,5),dpi=200)
ax1=fig.add_subplot(131)
ax2=fig.add_subplot(132)
ax3=fig.add_subplot(133)

ax1.scatter(df[mask_radio][mask_no]['Dur'],df[mask_radio][mask_no]['EF'],ec=cmap(5),facecolor='none',s=100,linewidths=1.5,alpha=1)
ax1.scatter(df[mask_radio][mask_yes]['Dur'],df[mask_radio][mask_yes]['EF'],ec=cmap(1),facecolor='none',s=100,linewidths=1.5,alpha=1)
ax1.set_xscale('log')
ax1.set_yscale('log')
ax1.plot(np.linspace(-1e4,1e4,100),np.linspace(-1e4,1e4,100)*0+10**np.log10(df[mask_no][mask_radio]['EF']).mean() , linestyle='--', alpha=0.6,
                         linewidth=3, color=cmap(5),label='Mean')
v_mean = 10**np.log10(df[mask_no][mask_radio]['EF']).mean()
text_str = f'$\\mathbf{{{v_mean:.1f}}}$'
ax1.text(0.52, 0.05, text_str,
         transform=ax1.transAxes,
         color=cmap(5),
         alpha=0.9,
         fontsize=13,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_yes][mask_radio]['EF']).mean()
text_str = f'$\\mathbf{{{v_mean:.1f}}}$'
ax1.text(0.22, 0.05, text_str,
         transform=ax1.transAxes,
         color=cmap(1),
         alpha=0.9,
         fontsize=13,
         fontweight='bold')


ax1.plot(np.linspace(-1e4,1e4,100),np.linspace(-1e4,1e4,100)*0+10**np.log10(df[mask_yes][mask_radio]['EF']).mean(), linestyle='--', alpha=0.6,
                         linewidth=3, color=cmap(1),label='Mean')

ax2.scatter(df[mask_radio][mask_no]['SF'],df[mask_radio][mask_no]['Dur'],ec=cmap(5),s=100,facecolor='none',
            linewidths=1.5,alpha=1,marker='o')
ax2.scatter(df[mask_radio][mask_yes]['SF'],df[mask_radio][mask_yes]['Dur'],ec=cmap(1),s=100,facecolor='none',
            linewidths=1.5,alpha=1,marker='o')
ax2.set_xscale('log')
ax2.set_yscale('log')
ax2.plot(np.linspace(-1e4,1e4,100) ,np.linspace(-1e4,1e4,100)*0+10**np.log10(df[mask_no][mask_radio]['Dur']).mean(), linestyle='--', alpha=0.6,
                         linewidth=3, color=cmap(5),label='Mean')
v_mean = 10**np.log10(df[mask_no][mask_radio]['Dur']).mean()
text_str = f'$\\mathbf{{{v_mean:.1f}}}$'
ax2.text(0.28, 0.05, text_str,
         transform=ax2.transAxes,
         color=cmap(5),
         alpha=0.9,
         fontsize=13,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_yes][mask_radio]['Dur']).mean()
text_str = f'$\\mathbf{{{v_mean:.1f}}}$'
ax2.text(0.68, 0.05, text_str,
         transform=ax2.transAxes,
         color=cmap(1),
         alpha=0.9,
         fontsize=13,
         fontweight='bold')


ax2.plot(np.linspace(-1e4,1e4,100) ,np.linspace(-1e4,1e4,100)*0+10**np.log10(df[mask_yes][mask_radio]['Dur']).mean(), linestyle='--', alpha=0.6,
                         linewidth=3, color=cmap(1),label='Mean')

ax3.scatter(df[mask_radio][mask_no]['EF'],df[mask_radio][mask_no]['SF'],ec=cmap(5),s=100,facecolor='none',
            linewidths=1.5,alpha=1,marker='o')
ax3.scatter(df[mask_radio][mask_yes]['EF'],df[mask_radio][mask_yes]['SF'],ec=cmap(1),s=100,facecolor='none',
            linewidths=1.5,alpha=1,marker='o')
ax3.plot(np.linspace(-1e4,1e4,100),np.linspace(-1e4,1e4,100)*0+10**np.log10(df[mask_no][mask_radio]['SF_p']).mean(), linestyle='--', alpha=0.6,
                         linewidth=3, color=cmap(5),label='Mean')
v_mean = 10**np.log10(df[mask_no][mask_radio]['SF_p']).mean()
text_str = f'$\\mathbf{{{v_mean:.1f}}}$'
ax3.text(0.43, 0.05, text_str,
         transform=ax3.transAxes,
         color=cmap(5),
         alpha=0.9,
         fontsize=13,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_yes][mask_radio]['SF_p']).mean()
text_str = f'$\\mathbf{{{v_mean:.1f}}}$'
ax3.text(0.67, 0.05, text_str,
         transform=ax3.transAxes,
         color=cmap(1),
         alpha=0.9,
         fontsize=13,
         fontweight='bold')


ax3.plot(np.linspace(-1e4,1e4,100),np.linspace(-1e4,1e4,100)*0+10**np.log10(df[mask_yes][mask_radio]['SF_p']).mean(),linestyle='--', alpha=0.6,
                         linewidth=3, color=cmap(1),label='Mean')
ax3.set_xscale('log')
ax3.set_yscale('log')

ax1.set_ylim(0.01,500)
ax1.set_xlim(1,5000)
ax2.set_xlim(1,500)
ax2.set_ylim(1,5000)
ax3.set_xlim(0.01,400)
ax3.set_ylim(1,500)

ax1.grid(True,alpha=0.5)
ax2.grid(True,alpha=0.5)
ax3.grid(True,alpha=0.5)


ax1.set_ylabel('End Frequency [MHz]',fontsize=20)
ax1.set_xlabel('Duration [Min]',fontsize=20)
ax2.set_ylabel('Duration [Min]',fontsize=20)
ax2.set_xlabel('Start Frequency [MHz]',fontsize=20)
ax3.set_ylabel('Start Frequency [MHz]',fontsize=20)
ax3.set_xlabel('End Frequency [MHz]',fontsize=20)
plt.subplots_adjust(
    wspace=0.35,)
plt.show()
