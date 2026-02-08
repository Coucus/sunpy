import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from scipy.stats import pearsonr
import matplotlib as mpl

# 解决弃用警告
cmap = mpl.colormaps["viridis"].resampled(10)
smap = mpl.colormaps["spring"].resampled(10)
# 1. 读数据
'''df = pd.read_excel('/Users/duan/Desktop/HCSEPDB-test.xlsx')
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
fig=plt.figure(figsize=(11.8,6.1),dpi=200)
ax1=fig.add_subplot(231)
ax2=fig.add_subplot(232)
ax3=fig.add_subplot(233)
num_bins=8
bin_width = (np.log10(np.max(df[mask_radio]['SF_p'])) - np.log10(np.min(df[mask_radio]['SF_p']))) / num_bins
bins0 = np.arange(np.log10(np.min(df[mask_radio]['SF_p'])), np.log10(np.max(df[mask_radio]['SF_p'])) + bin_width, bin_width)
hist, bin_edges = np.histogram(np.log10(df[mask_radio][mask_no]['SF_p']), bins=bins0)
ax1.bar(bin_edges[:-1],hist, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(5), label='Non-SEP')
ax1.plot(np.linspace(0,1e4,100)*0+np.log10(df[mask_radio][mask_no]['SF_p']).mean(), np.linspace(0,1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5))

hist, bin_edges = np.histogram(np.log10(df[mask_radio][mask_yes]['SF_p']), bins=bins0)
ax1.bar(bin_edges[:-1],-hist, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(1),label='SEP')
ax1.plot(np.linspace(0,-1e4,100)*0+np.log10(df[mask_radio][mask_yes]['SF_p']).mean(), np.linspace(0,-1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(1))
v_mean = 10**np.log10(df[mask_radio][mask_no]['SF_p']).mean()
text_str = f'$\\mathbf{{{v_mean:.0f}}}$'
ax1.text(0.51, 0.8, text_str,
         transform=ax1.transAxes,
         color=cmap(5),
         alpha=0.8,
         fontsize=12,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_radio][mask_yes]['SF_p']).mean()
text_str = f'$\\mathbf{{{v_mean:.0f}}}$'
ax1.text(0.55, 0.2, text_str,
         transform=ax1.transAxes,
         color=cmap(1),
         alpha=0.9,
         fontsize=12,
         fontweight='bold')

#---------------------------------------------------------------------------
bin_width = (np.log10(np.max(df[mask_radio]['EF'])) - np.log10(np.min(df[mask_radio]['EF']))) / num_bins
bins0 = np.arange(np.log10(np.min(df[mask_radio]['EF'])), np.log10(np.max(df[mask_radio]['EF'])) + bin_width, bin_width)
hist, bin_edges = np.histogram(np.log10(df[mask_radio][mask_no]['EF']), bins=bins0)

ax2.bar(bin_edges[:-1],hist, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(5))
ax2.plot(np.linspace(0,1e4,100)*0+np.log10(df[mask_radio][mask_no]['EF']).mean(), np.linspace(0,1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5),label='Mean')

hist, bin_edges = np.histogram(np.log10(df[mask_radio][mask_yes]['EF']), bins=bins0)
ax2.bar(bin_edges[:-1],-hist, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(1))
ax2.plot(np.linspace(0,-1e4,100)*0+np.log10(df[mask_radio][mask_yes]['EF']).mean(), np.linspace(0,-1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(1),label='Mean')
v_mean = 10**np.log10(df[mask_radio][mask_no]['EF']).mean()
text_str = f'$\\mathbf{{{v_mean:.1f}}}$'
ax2.text(0.58, 0.8, text_str,
         transform=ax2.transAxes,
         color=cmap(5),
         alpha=0.8,
         fontsize=12,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_radio][mask_yes]['EF']).mean()
text_str = f'$\\mathbf{{{v_mean:.1f}}}$'
ax2.text(0.4, 0.2, text_str,
         transform=ax2.transAxes,
         color=cmap(1),
         alpha=0.9,
         fontsize=12,
         fontweight='bold')
#---------------------------------------------------------------------------
bin_width = (np.log10(np.max(df[mask_radio]['Dur'])) - np.log10(np.min(df[mask_radio]['Dur']))) / num_bins
bins0 = np.arange(np.log10(np.min(df[mask_radio]['Dur'])), np.log10(np.max(df[mask_radio]['Dur'])) + bin_width, bin_width)
hist, bin_edges = np.histogram(np.log10(df[mask_radio][mask_no]['Dur']), bins=bins0)

ax3.bar(bin_edges[:-1],hist, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(5))
ax3.plot(np.linspace(0,1e4,100)*0+np.log10(df[mask_radio][mask_no]['Dur']).mean(), np.linspace(0,1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5),label='Mean')

hist, bin_edges = np.histogram(np.log10(df[mask_radio][mask_yes]['Dur']), bins=bins0)
ax3.bar(bin_edges[:-1],-hist, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(1))
ax3.plot(np.linspace(0,-1e4,100)*0+np.log10(df[mask_radio][mask_yes]['Dur']).mean(), np.linspace(0,-1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(1),label='Mean')
v_mean = 10**np.log10(df[mask_radio][mask_no]['Dur']).mean()
text_str = f'$\\mathbf{{{v_mean:.1f}}}$'
ax3.text(0.55, 0.8, text_str,
         transform=ax3.transAxes,
         color=cmap(5),
         alpha=0.8,
         fontsize=12,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_radio][mask_yes]['Dur']).mean()
text_str = f'$\\mathbf{{{v_mean:.1f}}}$'
ax3.text(0.44, 0.2, text_str,
         transform=ax3.transAxes,
         color=cmap(1),
         alpha=0.9,
         fontsize=12,
         fontweight='bold')

ax1.set_ylim(-35,35)
ax2.set_ylim(-35,35)
ax3.set_ylim(-35,35)


yticks = ax1.get_yticks()
custom_labels = [int(abs(label)) for label in yticks]
ax1.set_yticklabels(custom_labels)
ax2.set_yticklabels(custom_labels)
ax3.set_yticklabels(custom_labels)
ax1.grid(True, axis='y',alpha=0.3)
ax2.grid(True, axis='y',alpha=0.3)
ax3.grid(True, axis='y',alpha=0.3)
ax1.set_xlabel('Starting Frequency [MHz]',fontsize=13)
ax1.set_ylabel('Numbers',fontsize=13)
ax1.set_xticks([0,1,2])
ax1.set_xticklabels(['$10^{0}$','$10^{1}$','$10^{2}$'])

ax2.set_xlabel('Ending Frequency [MHz]',fontsize=13)
ax2.set_xticks([-2,-1,0,1,2])
ax2.set_xticklabels(['$10^{-2}$','$10^{-1}$','$10^{0}$','$10^{1}$','$10^{2}$'])

ax3.set_xlabel('Duration [Min]',fontsize=13)
ax3.set_xticks([0,1,2,3])
ax3.set_xticklabels(['$10^{0}$','$10^{1}$','$10^{2}$','$10^{3}$',])
#---------------------------------------------------
ax4=fig.add_subplot(234)
ax5=fig.add_subplot(235)
ax6=fig.add_subplot(236)
ax4.scatter(df[mask_radio][mask_no]['CME'],df[mask_radio][mask_no]['SF_p'],facecolor='none',s=80,ec=cmap(5),linewidths=1.3,label='Non-SEP')
ax4.scatter(df[mask_radio][mask_yes]['CME'],df[mask_radio][mask_yes]['SF_p'],facecolor='none',s=80,ec=cmap(1),linewidths=1.3,label='SEP')
corr, p = pearsonr(df[mask_radio]['CME'], df[mask_radio]['SF_p'])

ax4.text(0.05,0.15, 'r = %.2f' % corr, transform=ax4.transAxes,fontweight='bold',fontsize=12)
ax4.text(0.05,0.05, 'p = %.2f' % p, transform=ax4.transAxes,fontweight='bold',fontsize=12)
ax4.set_xscale('log')
ax4.set_yscale('log')


ax5.scatter(df[mask_radio][mask_no]['CME'],df[mask_radio][mask_no]['EF'],facecolor='none',s=80,ec=cmap(5),linewidths=1.3)
ax5.scatter(df[mask_radio][mask_yes]['CME'],df[mask_radio][mask_yes]['EF'],facecolor='none',s=80,ec=cmap(1),linewidths=1.3)
ax5.set_xscale('log')
ax5.set_yscale('log')
corr, p = pearsonr(df[mask_radio]['CME'], df[mask_radio]['EF'])
coefficients = np.polyfit(np.log10(df[mask_radio]['CME']),np.log10(df[mask_radio]['EF']),1)
polynomial = np.poly1d(coefficients)
x_fit = np.linspace(2.5, 3.4, 200)
y_fit = polynomial(x_fit)
ax5.plot(10**x_fit, 10**y_fit, linestyle='-', alpha=0.65,linewidth=2, color=smap(1))
ax5.text(0.05,0.15, 'r = %.2f' % corr, transform=ax5.transAxes,fontweight='bold',fontsize=12)
ax5.text(0.05,0.05, 'p = %.2f' % p, transform=ax5.transAxes,fontweight='bold',fontsize=12)


ax6.scatter(df[mask_radio][mask_no]['CME'],df[mask_radio][mask_no]['Dur'],facecolor='none',s=80,ec=cmap(5),linewidths=1.3)
ax6.scatter(df[mask_radio][mask_yes]['CME'],df[mask_radio][mask_yes]['Dur'],facecolor='none',s=80,ec=cmap(1),linewidths=1.3)
ax6.set_xscale('log')
ax6.set_yscale('log')
corr, p = pearsonr(df[mask_radio]['CME'], df[mask_radio]['Dur'])

coefficients = np.polyfit(np.log10(df[mask_radio]['CME']),np.log10(df[mask_radio]['Dur']),1)
polynomial = np.poly1d(coefficients)
x_fit = np.linspace(2.5, 3.4, 200)
y_fit = polynomial(x_fit)
ax6.plot(10**x_fit, 10**y_fit, linestyle='-', alpha=0.65,linewidth=2, color=smap(1))
ax6.text(0.7,0.15, 'r = %.2f' % corr, transform=ax6.transAxes,fontweight='bold',fontsize=12)
ax6.text(0.7,0.05, 'p = %.2f' % p, transform=ax6.transAxes,fontweight='bold',fontsize=12)

ax4.set_xticks([10**(2.4),10**(3.0),10**(3.6)])
ax4.set_xticklabels(['$10^{2.4}$','$10^{3.0}$','$10^{3.6}$'])
ax5.set_xticks([10**(2.4),10**(3.0),10**(3.6)])
ax5.set_xticklabels(['$10^{2.4}$','$10^{3.0}$','$10^{3.6}$'])
ax6.set_xticks([10**(2.4),10**(3.0),10**(3.6)])
ax6.set_xticklabels(['$10^{2.4}$','$10^{3.0}$','$10^{3.6}$'])
ax4.set_ylabel('Starting Frequency [MHz]',fontsize=13)
ax5.set_ylabel('Ending Frequency [MHz]',fontsize=13)
ax6.set_ylabel('Duration [min]',fontsize=13)
ax4.set_xlabel('CME speed [km/s]',fontsize=13)
ax5.set_xlabel('CME speed [km/s]',fontsize=13)
ax6.set_xlabel('CME speed [km/s]',fontsize=13)
ax1.text(0.01,1.02,'(a1)',transform=ax1.transAxes,
        color='k',fontsize=14,alpha=1)
ax4.text(0.01,1.02,'(a2)',transform=ax4.transAxes,
        color='k',fontsize=14,alpha=1)
ax2.text(0.01,1.02,'(b1)',transform=ax2.transAxes,
     color='k',fontsize=14,alpha=1)
ax5.text(0.01,1.02,'(b2)',transform=ax5.transAxes,
        color='k',fontsize=14,alpha=1)
ax3.text(0.01,1.02,'(c1)',transform=ax3.transAxes,
        color='k',fontsize=14,alpha=1)
ax6.text(0.01,1.02,'(c2)',transform=ax6.transAxes,
        color='k',fontsize=14,alpha=1)
ax4.grid(True,alpha=0.3)
ax5.grid(True,alpha=0.3)
ax6.grid(True,alpha=0.3)
ax1.legend(edgecolor='k',fontsize=9)
ax4.legend(fontsize=9,loc='lower right',edgecolor='k')
plt.tight_layout()
plt.show()