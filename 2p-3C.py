import numpy as np
from scipy.optimize import minimize
import matplotlib.pyplot as plt
import pandas as pd
import matplotlib as mpl
cmap = mpl.cm.get_cmap("viridis", 10)
smap = mpl.cm.get_cmap("spring",10)
amap=mpl.cm.get_cmap("RdBu",10)
tmap=mpl.cm.get_cmap("terrain",10)
file = '/Users/duan/Desktop/HCSEPDB-test.xlsx'
df = pd.read_excel(file, sheet_name=0)
mask_radio=df['SF']!='no'
mask_no = df['SEP'] == 'N'
mask_yes = df['SEP'] != 'N'
fig=plt.figure(figsize=(13,9),dpi=200)
ax1=fig.add_subplot(331)
ax2=fig.add_subplot(332)
ax3=fig.add_subplot(333)
mask_single=df['ARtype']==1
mask_multiple=df['ARtype']==2
mask_outside=df['ARtype']==3
num_bins=6
bin_width = (np.log10(np.max(df[mask_radio]['SF_p'])) - np.log10(np.min(df[mask_radio]['SF_p']))) / num_bins
bins0 = np.arange(np.log10(np.min(df[mask_radio]['SF_p'])), np.log10(np.max(df[mask_radio]['SF_p'])) + bin_width, bin_width)
hist, bin_edges = np.histogram(np.log10(df[mask_radio][mask_single][mask_no]['SF_p']), bins=bins0)
hist1, bin_edges1 = np.histogram(np.log10(df[mask_radio][mask_single][mask_yes]['SF_p']), bins=bins0)
ax1.bar(bin_edges[:-1],100*hist/66, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(5),linewidth=1.3,label='Non-SEP')
ax1.plot(np.linspace(0,1e4,100)*0+np.log10(df[mask_radio][mask_single][mask_no]['SF_p']).mean(), np.linspace(0,1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5))


ax1.bar(bin_edges1[:-1],-100*hist1/23, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(1),linewidth=1.3,label='SEP')
ax1.plot(np.linspace(0,-1e4,100)*0+np.log10(df[mask_radio][mask_single][mask_yes]['SF_p']).mean(), np.linspace(0,-1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(1))
'''ax1.scatter(df[mask_radio][mask_single][mask_no]['EF'],df[mask_radio][mask_single][mask_no]['Dur'],ec=cmap(5),facecolor='none',s=70,linewidths=1.5,alpha=0.8)
ax1.scatter(df[mask_radio][mask_single][mask_yes]['EF'],df[mask_radio][mask_single][mask_yes]['Dur'],ec=cmap(1),facecolor='none',s=70,linewidths=1.5,alpha=0.8)

ax1.set_xscale('log')
ax1.set_yscale('log')'''

v_mean = 10**np.log10(df[mask_no][mask_radio][mask_single]['SF_p']).mean()
print(len(df[mask_no][mask_radio][mask_single]['SF_p']))
print(len(df[mask_yes][mask_radio][mask_single]['SF_p']))
text_str = f'$\\mathbf{{SF}}_{{\\mathbf{{mean}}}}=\\mathbf{{{v_mean:.1f}}}$'
ax1.text(0.05, 0.12, text_str,
         transform=ax1.transAxes,
         color=cmap(5),
         alpha=1,
         fontsize=11,
         fontweight='bold')
ax1.text(0.8, 0.12, 'N=65',
         transform=ax1.transAxes,
         color=cmap(5),
         alpha=1,
         fontsize=11,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_yes][mask_radio][mask_single]['SF_p']).mean()
text_str = f'$\\mathbf{{SF}}_{{\\mathbf{{mean}}}}=\\mathbf{{{v_mean:.1f}}}$'
ax1.text(0.05, 0.02, text_str,
         transform=ax1.transAxes,
         color=cmap(1),
         alpha=1,
         fontsize=11,
         fontweight='bold')
ax1.text(0.8, 0.02, 'N=21',
         transform=ax1.transAxes,
         color=cmap(1),
         alpha=1,
         fontsize=11,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_radio][mask_single]['SF_p']).mean()
text_str = f'$\\mathbf{{SF}}_{{\\mathbf{{mean}}}}=\\mathbf{{{v_mean:.1f}}}$'
ax1.text(0.05, 0.22, text_str,
         transform=ax1.transAxes,
         color=smap(1),
         alpha=0.5,
         fontsize=11,
         fontweight='bold')

ax1.set_ylim(-65,65)
num_bins=6
ax4=fig.add_subplot(334)
bin_width = (np.log10(np.max(df[mask_radio]['EF'])) - np.log10(np.min(df[mask_radio]['EF']))) / num_bins
bins0 = np.linspace(
    np.log10(np.min(df[mask_radio]['EF'])),
    np.log10(np.max(df[mask_radio]['EF'])),
    num_bins + 1
)
hist, bin_edges = np.histogram(np.log10(df[mask_radio][mask_single][mask_no]['EF']), bins=bins0)
hist1, bin_edges1 = np.histogram(np.log10(df[mask_radio][mask_single][mask_yes]['EF']), bins=bins0)
print(hist,hist1)
ax4.bar(bin_edges[:-1],100*hist/66, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(5),linewidth=1.3)
ax4.plot(np.linspace(0,1e4,100)*0+np.log10(df[mask_radio][mask_single][mask_no]['EF']).mean(), np.linspace(0,1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5),label='Mean')

ax4.bar(bin_edges1[:-1],-100*hist1/23, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(1),linewidth=1.3)
ax4.plot(np.linspace(0,-1e4,100)*0+np.log10(df[mask_radio][mask_single][mask_yes]['EF']).mean(), np.linspace(0,-1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(1),label='Mean')
v_mean = 10**np.log10(df[mask_no][mask_radio][mask_single]['EF']).mean()
text_str = f'$\\mathbf{{EF}}_{{\\mathbf{{mean}}}}=\\mathbf{{{v_mean:.1f}}}$'
ax4.text(0.55, 0.12, text_str,
         transform=ax4.transAxes,
         color=cmap(5),
         alpha=1,
         fontsize=11,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_yes][mask_radio][mask_single]['EF']).mean()
text_str = f'$\\mathbf{{EF}}_{{\\mathbf{{mean}}}}=\\mathbf{{{v_mean:.1f}}}$'
ax4.text(0.55, 0.02, text_str,
         transform=ax4.transAxes,
         color=cmap(1),
         alpha=1,
         fontsize=11,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_radio][mask_single]['EF']).mean()
text_str = f'$\\mathbf{{EF}}_{{\\mathbf{{mean}}}}=\\mathbf{{{v_mean:.1f}}}$'
ax4.text(0.55, 0.22, text_str,
         transform=ax4.transAxes,
         color=smap(1),
         alpha=0.5,
         fontsize=11,
         fontweight='bold')
ax4.set_ylim(-65,65)

num_bins=6
ax7=fig.add_subplot(337)
bins0 = np.linspace(
    np.log10(np.min(df[mask_radio]['Dur'])),
    np.log10(np.max(df[mask_radio]['Dur'])),
    num_bins + 1
)
bin_width = (np.log10(np.max(df[mask_radio]['Dur'])) - np.log10(np.min(df[mask_radio]['Dur']))) / num_bins
bins0 = np.arange(np.log10(np.min(df[mask_radio]['Dur'])), np.log10(np.max(df[mask_radio]['Dur'])) + bin_width, bin_width)
hist, bin_edges = np.histogram(np.log10(df[mask_radio][mask_single][mask_no]['Dur']), bins=bins0)
hist1, bin_edges1 = np.histogram(np.log10(df[mask_radio][mask_single][mask_yes]['Dur']), bins=bins0)
ax7.bar(bin_edges[:-1],100*hist/66, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(5),linewidth=1.3)
ax7.plot(np.linspace(0,1e4,100)*0+np.log10(df[mask_radio][mask_single][mask_no]['Dur']).mean(), np.linspace(0,1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5),label='Mean')


ax7.bar(bin_edges1[:-1],-100*hist1/23, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(1),linewidth=1.3)
ax7.plot(np.linspace(0,-1e4,100)*0+np.log10(df[mask_radio][mask_single][mask_yes]['Dur']).mean(), np.linspace(0,-1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(1),label='Mean')
v_mean = 10**np.log10(df[mask_no][mask_radio][mask_single]['Dur']).mean()
text_str = f'$\\mathbf{{Dur}}_{{\\mathbf{{mean}}}}=\\mathbf{{{v_mean:.1f}}}$'
ax7.text(0.05, 0.12, text_str,
         transform=ax7.transAxes,
         color=cmap(5),
         alpha=1,
         fontsize=11,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_yes][mask_radio][mask_single]['Dur']).mean()
text_str = f'$\\mathbf{{Dur}}_{{\\mathbf{{mean}}}}=\\mathbf{{{v_mean:.1f}}}$'
ax7.text(0.05, 0.02, text_str,
         transform=ax7.transAxes,
         color=cmap(1),
         alpha=1,
         fontsize=11,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_radio][mask_single]['Dur']).mean()
text_str = f'$\\mathbf{{Dur}}_{{\\mathbf{{mean}}}}=\\mathbf{{{v_mean:.1f}}}$'
ax7.text(0.05, 0.22, text_str,
         transform=ax7.transAxes,
         color=smap(1),
         alpha=0.5,
         fontsize=11,
         fontweight='bold')
ax7.set_ylim(-65,65)


'''ax2.scatter(df[mask_radio][mask_multiple][mask_no]['EF'],df[mask_radio][mask_multiple][mask_no]['Dur'],c=cmap(5),s=70,
            linewidths=2,alpha=1,marker='x')
ax2.scatter(df[mask_radio][mask_multiple][mask_yes]['EF'],df[mask_radio][mask_multiple][mask_yes]['Dur'],c=cmap(1),s=70,
            linewidths=2,alpha=1,marker='x')
ax2.plot(np.linspace(-1e4,1e4,100)*0+10**np.log10(df[mask_no][mask_radio][mask_multiple]['EF']).mean(), np.linspace(-1e4,1e4,100) , linestyle='--', alpha=0.6,
                         linewidth=3, color=cmap(5),label='Mean')
v_mean = 10**np.log10(df[mask_no][mask_radio][mask_multiple]['EF']).mean()
text_str = f'$\\mathbf{{{v_mean:.1f}}}$'
ax2.text(0.62, 0.1, text_str,
         transform=ax2.transAxes,
         color=cmap(5),
         alpha=0.9,
         fontsize=10,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_yes][mask_radio][mask_multiple]['EF']).mean()
text_str = f'$\\mathbf{{{v_mean:.1f}}}$'
ax2.text(0.28, 0.1, text_str,
         transform=ax2.transAxes,
         color=cmap(1),
         alpha=0.9,
         fontsize=10,
         fontweight='bold')


ax2.plot(np.linspace(-1e4,1e4,100)*0+10**np.log10(df[mask_yes][mask_radio][mask_multiple]['EF']).mean(), np.linspace(-1e4,1e4,100) , linestyle='--', alpha=0.6,
                         linewidth=3, color=cmap(1),label='Mean')
ax2.set_xscale('log')
ax2.set_yscale('log')

ax3.scatter(df[mask_radio][mask_outside][mask_no]['EF'],df[mask_radio][mask_outside][mask_no]['Dur'],c=cmap(5),s=100,
            linewidths=2,alpha=1,marker='+')
ax3.scatter(df[mask_radio][mask_outside][mask_yes]['EF'],df[mask_radio][mask_outside][mask_yes]['Dur'],c=cmap(1),s=100,
            linewidths=2,alpha=1,marker='+')
ax3.plot(np.linspace(-1e4,1e4,100)*0+10**np.log10(df[mask_no][mask_radio][mask_outside]['EF']).mean(), np.linspace(-1e4,1e4,100) , linestyle='--', alpha=0.6,
                         linewidth=3, color=cmap(5),label='Mean')
v_mean = 10**np.log10(df[mask_no][mask_radio][mask_outside]['EF']).mean()
text_str = f'$\\mathbf{{{v_mean:.1f}}}$'
ax3.text(0.62, 0.1, text_str,
         transform=ax3.transAxes,
         color=cmap(5),
         alpha=0.9,
         fontsize=10,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_yes][mask_radio][mask_outside]['EF']).mean()
text_str = f'$\\mathbf{{{v_mean:.1f}}}$'
ax3.text(0.28, 0.1, text_str,
         transform=ax3.transAxes,
         color=cmap(1),
         alpha=0.9,
         fontsize=10,
         fontweight='bold')


ax3.plot(np.linspace(-1e4,1e4,100)*0+10**np.log10(df[mask_yes][mask_radio][mask_outside]['EF']).mean(), np.linspace(-1e4,1e4,100) , linestyle='--', alpha=0.6,
                         linewidth=3, color=cmap(1),label='Mean')
ax3.set_xscale('log')
ax3.set_yscale('log')


ax2.set_xlim(0.01,200)
ax3.set_xlim(0.01,200)

ax2.set_ylim(1,5000)
ax3.set_ylim(1,5000)

ax1.set_title('Single',fontsize=20)
ax2.set_title('Multiple',fontsize=20)
ax3.set_title('Outisde',fontsize=20)

ax1.set_xlabel('End frequency [MHz]')
ax1.set_ylabel('Duration [Min]')
ax2.set_xlabel('End frequency [MHz]')
ax3.set_xlabel('End frequency [MHz]')

ax1.grid(True,alpha=0.5)
ax2.grid(True,alpha=0.5)
ax3.grid(True,alpha=0.5)

ax4=fig.add_subplot(334)
ax5=fig.add_subplot(335)
ax6=fig.add_subplot(336)
ax4.scatter(df[mask_radio][mask_single][mask_no]['Dur'],df[mask_radio][mask_single][mask_no]['SF'],ec=cmap(5),facecolor='none',s=70,linewidths=1.5,alpha=0.8)
ax4.scatter(df[mask_radio][mask_single][mask_yes]['Dur'],df[mask_radio][mask_single][mask_yes]['SF'],ec=cmap(1),facecolor='none',s=70,linewidths=1.5,alpha=0.8)
ax4.set_xscale('log')
ax4.set_yscale('log')
ax4.plot(np.linspace(-1e4,1e4,100)*0+10**np.log10(df[mask_no][mask_radio][mask_single]['Dur']).mean(), np.linspace(-1e4,1e4,100) , linestyle='--', alpha=0.6,
                         linewidth=3, color=cmap(5),label='Mean')
v_mean = 10**np.log10(df[mask_no][mask_radio][mask_single]['Dur']).mean()
text_str = f'$\\mathbf{{{v_mean:.0f}}}$'
ax4.text(0.34, 0.1, text_str,
         transform=ax4.transAxes,
         color=cmap(5),
         alpha=0.9,
         fontsize=10,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_yes][mask_radio][mask_single]['Dur']).mean()
text_str = f'$\\mathbf{{{v_mean:.0f}}}$'
ax4.text(0.63, 0.1, text_str,
         transform=ax4.transAxes,
         color=cmap(1),
         alpha=0.9,
         fontsize=10,
         fontweight='bold')


ax4.plot(np.linspace(-1e4,1e4,100)*0+10**np.log10(df[mask_yes][mask_radio][mask_single]['Dur']).mean(), np.linspace(-1e4,1e4,100) , linestyle='--', alpha=0.6,
                         linewidth=3, color=cmap(1),label='Mean')


ax5.scatter(df[mask_radio][mask_multiple][mask_no]['Dur'],df[mask_radio][mask_multiple][mask_no]['SF'],c=cmap(5),s=70,
            linewidths=2,alpha=1,marker='x')
ax5.scatter(df[mask_radio][mask_multiple][mask_yes]['Dur'],df[mask_radio][mask_multiple][mask_yes]['SF'],c=cmap(1),s=70,
            linewidths=2,alpha=1,marker='x')
ax5.set_xscale('log')
ax5.set_yscale('log')
ax5.plot(10**np.log10(df[mask_yes][mask_radio][mask_multiple]['Dur']).mean()+0*np.linspace(-1e4,1e4,100), np.linspace(-1e4,1e4,100) , linestyle='--', alpha=0.6,
                         linewidth=3, color=cmap(1),label='Mean')
ax5.plot(10**np.log10(df[mask_no][mask_radio][mask_multiple]['Dur']).mean()+0*np.linspace(-1e4,1e4,100), np.linspace(-1e4,1e4,100) , linestyle='--', alpha=0.6,
                         linewidth=3, color=cmap(5),label='Mean')
v_mean = 10**np.log10(df[mask_no][mask_radio][mask_multiple]['Dur']).mean()
text_str = f'$\\mathbf{{{v_mean:.0f}}}$'
ax5.text(0.35, 0.1, text_str,
         transform=ax5.transAxes,
         color=cmap(5),
         alpha=0.9,
         fontsize=10,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_yes][mask_radio][mask_multiple]['Dur']).mean()
text_str = f'$\\mathbf{{{v_mean:.0f}}}$'
ax5.text(0.62, 0.1, text_str,
         transform=ax5.transAxes,
         color=cmap(1),
         alpha=0.9,
         fontsize=10,
         fontweight='bold')

ax6.scatter(df[mask_radio][mask_outside][mask_no]['Dur'],df[mask_radio][mask_outside][mask_no]['SF'],c=cmap(5),s=100,
            linewidths=2,alpha=1,marker='+')
ax6.scatter(df[mask_radio][mask_outside][mask_yes]['Dur'],df[mask_radio][mask_outside][mask_yes]['SF'],c=cmap(1),s=100,
            linewidths=2,alpha=1,marker='+')
ax6.set_xscale('log')
ax6.set_yscale('log')
ax6.plot(10**np.log10(df[mask_yes][mask_radio][mask_outside]['Dur']).mean()+0*np.linspace(-1e4,1e4,100), np.linspace(-1e4,1e4,100) , linestyle='--', alpha=0.6,
                         linewidth=3, color=cmap(1),label='Mean')
ax6.plot(10**np.log10(df[mask_no][mask_radio][mask_outside]['Dur']).mean()+0*np.linspace(-1e4,1e4,100), np.linspace(-1e4,1e4,100) , linestyle='--', alpha=0.6,
                         linewidth=3, color=cmap(5),label='Mean')
v_mean = 10**np.log10(df[mask_no][mask_radio][mask_outside]['Dur']).mean()
text_str = f'$\\mathbf{{{v_mean:.0f}}}$'
ax6.text(0.35, 0.1, text_str,
         transform=ax6.transAxes,
         color=cmap(5),
         alpha=0.9,
         fontsize=10,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_yes][mask_radio][mask_outside]['Dur']).mean()
text_str = f'$\\mathbf{{{v_mean:.0f}}}$'
ax6.text(0.65, 0.1, text_str,
         transform=ax6.transAxes,
         color=cmap(1),
         alpha=0.9,
         fontsize=10,
         fontweight='bold')

ax4.set_ylim(0.1,400)
ax5.set_ylim(0.1,400)
ax6.set_ylim(0.1,400)
ax4.set_xlim(1,5000)
ax5.set_xlim(1,5000)
ax6.set_xlim(1,5000)



ax4.set_ylabel('Start frequency [MHz]')
ax4.set_xlabel('Duration [Min]')
ax5.set_xlabel('Duration [Min]')
ax6.set_xlabel('Duration [Min]')

ax4.grid(True,alpha=0.5)
ax5.grid(True,alpha=0.5)
ax6.grid(True,alpha=0.5)

ax7=fig.add_subplot(337)
ax8=fig.add_subplot(338)
ax9=fig.add_subplot(339)
ax7.scatter(df[mask_radio][mask_single][mask_no]['SF'],df[mask_radio][mask_single][mask_no]['EF'],ec=cmap(5),facecolor='none',s=70,linewidths=1.5,alpha=0.8)
ax7.scatter(df[mask_radio][mask_single][mask_yes]['SF'],df[mask_radio][mask_single][mask_yes]['EF'],ec=cmap(1),facecolor='none',s=70,linewidths=1.5,alpha=0.8)
ax7.set_xscale('log')
ax7.set_yscale('log')

ax7.plot(np.linspace(-1e4,1e4,100)*0+10**np.log10(df[mask_radio][mask_no][mask_single]['SF_p']).mean(), np.linspace(-1e4,1e4,100) , linestyle='--', alpha=0.6,
                         linewidth=3, color=cmap(5),label='Mean')
v_mean = 10**np.log10(df[mask_no][mask_radio][mask_single]['SF_p']).mean()
text_str = f'$\\mathbf{{{v_mean:.0f}}}$'
ax7.text(0.52, 0.1, text_str,
         transform=ax7.transAxes,
         color=cmap(5),
         alpha=0.9,
         fontsize=10,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_yes][mask_radio][mask_single]['SF_p']).mean()
text_str = f'$\\mathbf{{{v_mean:.0f}}}$'
ax7.text(0.7, 0.1, text_str,
         transform=ax7.transAxes,
         color=cmap(1),
         alpha=0.9,
         fontsize=10,
         fontweight='bold')


ax7.plot(np.linspace(-1e4,1e4,100)*0+10**np.log10(df[mask_yes][mask_radio][mask_single]['SF_p']).mean(), np.linspace(-1e4,1e4,100) , linestyle='--', alpha=0.6,
                         linewidth=3, color=cmap(1),label='Mean')
ax8.scatter(df[mask_radio][mask_multiple][mask_no]['SF'],df[mask_radio][mask_multiple][mask_no]['EF'],c=cmap(5),s=70,
         linewidths=2,alpha=1,marker='x')
ax8.scatter(df[mask_radio][mask_multiple][mask_yes]['SF'],df[mask_radio][mask_multiple][mask_yes]['EF'],c=cmap(1),s=70,
            linewidths=2,alpha=1,marker='x')
ax8.set_xscale('log')
ax8.set_yscale('log')
ax8.plot(np.linspace(-1e4,1e4,100)*0+10**np.log10(df[mask_radio][mask_no][mask_multiple]['SF_p']).mean(), np.linspace(-1e4,1e4,100) , linestyle='--', alpha=0.6,
                         linewidth=3, color=cmap(5),label='Mean')
v_mean = 10**np.log10(df[mask_no][mask_radio][mask_multiple]['SF_p']).mean()
text_str = f'$\\mathbf{{{v_mean:.0f}}}$'
ax8.text(0.52, 0.1, text_str,
         transform=ax8.transAxes,
         color=cmap(5),
         alpha=0.9,
         fontsize=10,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_yes][mask_radio][mask_multiple]['SF_p']).mean()
text_str = f'$\\mathbf{{{v_mean:.0f}}}$'
ax8.text(0.7, 0.1, text_str,
         transform=ax8.transAxes,
         color=cmap(1),
         alpha=0.9,
         fontsize=10,
         fontweight='bold')


ax8.plot(np.linspace(-1e4,1e4,100)*0+10**np.log10(df[mask_yes][mask_radio][mask_multiple]['SF_p']).mean(), np.linspace(-1e4,1e4,100) , linestyle='--', alpha=0.6,
                         linewidth=3, color=cmap(1),label='Mean')

ax9.scatter(df[mask_radio][mask_outside][mask_no]['SF'],df[mask_radio][mask_outside][mask_no]['EF'],c=cmap(5),s=100,
         linewidths=2,alpha=1,marker='+')
ax9.scatter(df[mask_radio][mask_outside][mask_yes]['SF'],df[mask_radio][mask_outside][mask_yes]['EF'],c=cmap(1),s=100,
            linewidths=2,alpha=1,marker='+')
ax9.set_xscale('log')
ax9.set_yscale('log')
ax9.plot(np.linspace(-1e4,1e4,100)*0+10**np.log10(df[mask_radio][mask_no][mask_outside]['SF_p']).mean(), np.linspace(-1e4,1e4,100) , linestyle='--', alpha=0.6,
                         linewidth=3, color=cmap(5),label='Mean')
v_mean = 10**np.log10(df[mask_no][mask_radio][mask_outside]['SF_p']).mean()
text_str = f'$\\mathbf{{{v_mean:.0f}}}$'
ax9.text(0.43, 0.1, text_str,
         transform=ax9.transAxes,
         color=cmap(5),
         alpha=0.9,
         fontsize=10,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_yes][mask_radio][mask_outside]['SF_p']).mean()
text_str = f'$\\mathbf{{{v_mean:.0f}}}$'
ax9.text(0.7, 0.1, text_str,
         transform=ax9.transAxes,
         color=cmap(1),
         alpha=0.9,
         fontsize=10,
         fontweight='bold')


ax9.plot(np.linspace(-1e4,1e4,100)*0+10**np.log10(df[mask_yes][mask_radio][mask_outside]['SF_p']).mean(), np.linspace(-1e4,1e4,100) , linestyle='--', alpha=0.6,
                         linewidth=3, color=cmap(1),label='Mean')

ax7.set_ylim(0.001,400)
ax8.set_ylim(0.001,400)
ax9.set_ylim(0.001,400)
ax7.set_xlim(1,500)
ax8.set_xlim(1,500)
ax9.set_xlim(1,500)



ax7.set_ylabel('End frequency [MHz]')
ax7.set_xlabel('Start frequency [MHz]')
ax8.set_xlabel('Start frequency [MHz]')
ax9.set_xlabel('Start frequency [MHz]')

ax7.grid(True,alpha=0.5)
ax8.grid(True,alpha=0.5)
ax9.grid(True,alpha=0.5)
'''


bin_width = (np.log10(np.max(df[mask_radio]['SF_p'])) - np.log10(np.min(df[mask_radio]['SF_p']))) / 8
bins0 = np.linspace(
    np.log10(np.min(df[mask_radio]['SF_p'])),
    np.log10(np.max(df[mask_radio]['SF_p'])),
    8 + 1
)
hist, bin_edges = np.histogram(np.log10(df[mask_radio][mask_multiple][mask_no]['SF_p']), bins=bins0)
hist1, bin_edges1 = np.histogram(np.log10(df[mask_radio][mask_multiple][mask_yes]['SF_p']), bins=bins0)
ax2.bar(bin_edges[:-1],100*hist/8, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(5),linewidth=1.3)
ax2.plot(np.linspace(0,1e4,100)*0+np.log10(df[mask_radio][mask_multiple][mask_no]['SF_p']).mean(), np.linspace(0,1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5),label='Mean')


ax2.bar(bin_edges1[:-1],-100*hist1/7, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(1),linewidth=1.3)
ax2.plot(np.linspace(0,-1e4,100)*0+np.log10(df[mask_radio][mask_multiple][mask_yes]['SF_p']).mean(), np.linspace(0,-1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(1),label='Mean')
'''ax1.scatter(df[mask_radio][mask_single][mask_no]['EF'],df[mask_radio][mask_single][mask_no]['Dur'],ec=cmap(5),facecolor='none',s=70,linewidths=1.5,alpha=0.8)
ax1.scatter(df[mask_radio][mask_single][mask_yes]['EF'],df[mask_radio][mask_single][mask_yes]['Dur'],ec=cmap(1),facecolor='none',s=70,linewidths=1.5,alpha=0.8)

ax1.set_xscale('log')
ax1.set_yscale('log')'''

v_mean = 10**np.log10(df[mask_no][mask_radio][mask_multiple]['SF_p']).mean()
print(len(df[mask_no][mask_radio][mask_multiple]['SF_p']))
print(len(df[mask_yes][mask_radio][mask_multiple]['SF_p']))
text_str = f'$\\mathbf{{SF}}_{{\\mathbf{{mean}}}}=\\mathbf{{{v_mean:.1f}}}$'
ax2.text(0.02, 0.12, text_str,
         transform=ax2.transAxes,
         color=cmap(5),
         alpha=1,
         fontsize=11,
         fontweight='bold')
ax2.text(0.8, 0.12, 'N=8',
         transform=ax2.transAxes,
         color=cmap(5),
         alpha=1,
         fontsize=11,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_yes][mask_radio][mask_multiple]['SF_p']).mean()
text_str = f'$\\mathbf{{SF}}_{{\\mathbf{{mean}}}}=\\mathbf{{{v_mean:.1f}}}$'
ax2.text(0.02, 0.02, text_str,
         transform=ax2.transAxes,
         color=cmap(1),
         alpha=1,
         fontsize=11,
         fontweight='bold')
ax2.text(0.8, 0.02, 'N=7',
         transform=ax2.transAxes,
         color=cmap(1),
         alpha=1,
         fontsize=11,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_radio][mask_multiple]['SF_p']).mean()
text_str = f'$\\mathbf{{SF}}_{{\\mathbf{{mean}}}}=\\mathbf{{{v_mean:.1f}}}$'
ax2.text(0.02, 0.22, text_str,
         transform=ax2.transAxes,
         color=smap(1),
         alpha=0.5,
         fontsize=11,
         fontweight='bold')



ax2.set_ylim(-65,65)

ax5=fig.add_subplot(335)

bin_width = (np.log10(np.max(df[mask_radio]['EF'])) - np.log10(np.min(df[mask_radio]['EF']))) / num_bins
bins0 = np.linspace(
    np.log10(np.min(df[mask_radio]['EF'])),
    np.log10(np.max(df[mask_radio]['EF'])),
    num_bins + 1
)
hist, bin_edges = np.histogram(np.log10(df[mask_radio][mask_multiple][mask_no]['EF']), bins=bins0)
hist1, bin_edges1 = np.histogram(np.log10(df[mask_radio][mask_multiple][mask_yes]['EF']), bins=bins0)
ax5.bar(bin_edges[:-1],100*hist/8, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(5),linewidth=1.3)
ax5.plot(np.linspace(0,1e4,100)*0+np.log10(df[mask_radio][mask_multiple][mask_no]['EF']).mean(), np.linspace(0,1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5),label='Mean')


ax5.bar(bin_edges1[:-1],-100*hist1/7, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(1),linewidth=1.3)
ax5.plot(np.linspace(0,-1e4,100)*0+np.log10(df[mask_radio][mask_multiple][mask_yes]['EF']).mean(), np.linspace(0,-1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(1),label='Mean')
v_mean = 10**np.log10(df[mask_no][mask_radio][mask_multiple]['EF']).mean()
text_str = f'$\\mathbf{{EF}}_{{\\mathbf{{mean}}}}=\\mathbf{{{v_mean:.1f}}}$'
ax5.text(0.55, 0.12, text_str,
         transform=ax5.transAxes,
         color=cmap(5),
         alpha=1,
         fontsize=11,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_yes][mask_radio][mask_multiple]['EF']).mean()
text_str = f'$\\mathbf{{EF}}_{{\\mathbf{{mean}}}}=\\mathbf{{{v_mean:.1f}}}$'
ax5.text(0.55, 0.02, text_str,
         transform=ax5.transAxes,
         color=cmap(1),
         alpha=1,
         fontsize=11,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_radio][mask_multiple]['EF']).mean()
text_str = f'$\\mathbf{{EF}}_{{\\mathbf{{mean}}}}=\\mathbf{{{v_mean:.1f}}}$'
ax5.text(0.55, 0.22, text_str,
         transform=ax5.transAxes,
         color=smap(1),
         alpha=0.5,
         fontsize=11,
         fontweight='bold')
ax5.set_ylim(-65,65)
num_bins=5

ax8=fig.add_subplot(338)
bin_width = (np.log10(np.max(df[mask_radio][mask_multiple]['Dur'])) - np.log10(np.min(df[mask_radio][mask_multiple]['Dur']))) / num_bins
bins0 = np.arange(np.log10(np.min(df[mask_radio]['Dur'])), np.log10(np.max(df[mask_radio]['Dur'])) + bin_width, bin_width)
hist, bin_edges = np.histogram(np.log10(df[mask_radio][mask_multiple][mask_no]['Dur']), bins=bins0)
hist1, bin_edges1 = np.histogram(np.log10(df[mask_radio][mask_multiple][mask_yes]['Dur']), bins=bins0)
ax8.bar(bin_edges[:-1],100*hist/8, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(5),linewidth=1.3)
ax8.plot(np.linspace(0,1e4,100)*0+np.log10(df[mask_radio][mask_multiple][mask_no]['Dur']).mean(), np.linspace(0,1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5),label='Mean')


ax8.bar(bin_edges1[:-1],-100*hist1/7, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(1),linewidth=1.3)
ax8.plot(np.linspace(0,-1e4,100)*0+np.log10(df[mask_radio][mask_multiple][mask_yes]['Dur']).mean(), np.linspace(0,-1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(1),label='Mean')
v_mean = 10**np.log10(df[mask_no][mask_radio][mask_multiple]['Dur']).mean()
text_str = f'$\\mathbf{{Dur}}_{{\\mathbf{{mean}}}}=\\mathbf{{{v_mean:.1f}}}$'
ax8.text(0.1, 0.2, text_str,
         transform=ax8.transAxes,
         color=cmap(5),
         alpha=1,
         fontsize=11,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_yes][mask_radio][mask_multiple]['Dur']).mean()
text_str = f'$\\mathbf{{Dur}}_{{\\mathbf{{mean}}}}=\\mathbf{{{v_mean:.1f}}}$'
ax8.text(0.1, 0.1, text_str,
         transform=ax8.transAxes,
         color=cmap(1),
         alpha=1,
         fontsize=11,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_radio][mask_multiple]['Dur']).mean()
text_str = f'$\\mathbf{{Dur}}_{{\\mathbf{{mean}}}}=\\mathbf{{{v_mean:.1f}}}$'
ax8.text(0.1, 0.3, text_str,
         transform=ax8.transAxes,
         color=smap(1),
         alpha=0.5,
         fontsize=11,
         fontweight='bold')
ax8.set_ylim(-65,65)

num_bins=6

bin_width = (np.log10(np.max(df[mask_radio]['SF_p'])) - np.log10(np.min(df[mask_radio]['SF_p']))) / 7
bins0 = np.linspace(
    np.log10(np.min(df[mask_radio]['SF_p'])),
    np.log10(np.max(df[mask_radio]['SF_p'])),
    7 + 1
)
hist, bin_edges = np.histogram(np.log10(df[mask_radio][mask_outside][mask_no]['SF_p']), bins=bins0)
hist1, bin_edges1 = np.histogram(np.log10(df[mask_radio][mask_outside][mask_yes]['SF_p']), bins=bins0)
ax3.bar(bin_edges[:-1],100*hist/14, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(5),linewidth=1.3)
ax3.plot(np.linspace(0,1e4,100)*0+np.log10(df[mask_radio][mask_outside][mask_no]['SF_p']).mean(), np.linspace(0,1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5),label='Mean')


ax3.bar(bin_edges[:-1],-100*hist1/14, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(1),linewidth=1.3)
ax3.plot(np.linspace(0,-1e4,100)*0+np.log10(df[mask_radio][mask_outside][mask_yes]['SF_p']).mean(), np.linspace(0,-1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(1),label='Mean')
'''ax1.scatter(df[mask_radio][mask_single][mask_no]['EF'],df[mask_radio][mask_single][mask_no]['Dur'],ec=cmap(5),facecolor='none',s=70,linewidths=1.5,alpha=0.8)
ax1.scatter(df[mask_radio][mask_single][mask_yes]['EF'],df[mask_radio][mask_single][mask_yes]['Dur'],ec=cmap(1),facecolor='none',s=70,linewidths=1.5,alpha=0.8)

ax1.set_xscale('log')
ax1.set_yscale('log')'''

v_mean = 10**np.log10(df[mask_no][mask_radio][mask_outside]['SF_p']).mean()
print(len(df[mask_no][mask_radio][mask_outside]['SF_p']))
print(len(df[mask_yes][mask_radio][mask_outside]['SF_p']))
text_str = f'$\\mathbf{{SF}}_{{\\mathbf{{mean}}}}=\\mathbf{{{v_mean:.1f}}}$'
ax3.text(0.01, 0.15, text_str,
         transform=ax3.transAxes,
         color=cmap(5),
         alpha=1,
         fontsize=11,
         fontweight='bold')
ax3.text(0.8, 0.12, 'N=14',
         transform=ax3.transAxes,
         color=cmap(5),
         alpha=1,
         fontsize=11,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_yes][mask_radio][mask_outside]['SF_p']).mean()
text_str = f'$\\mathbf{{SF}}_{{\\mathbf{{mean}}}}=\\mathbf{{{v_mean:.1f}}}$'
ax3.text(0.01, 0.05, text_str,
         transform=ax3.transAxes,
         color=cmap(1),
         alpha=1,
         fontsize=11,
         fontweight='bold')
ax3.text(0.8, 0.02, 'N=14',
         transform=ax3.transAxes,
         color=cmap(1),
         alpha=1,
         fontsize=11,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_radio][mask_outside]['SF_p']).mean()
text_str = f'$\\mathbf{{SF}}_{{\\mathbf{{mean}}}}=\\mathbf{{{v_mean:.1f}}}$'
ax3.text(0.01, 0.25, text_str,
         transform=ax3.transAxes,
         color=smap(1),
         alpha=0.5,
         fontsize=11,
         fontweight='bold')



ax3.set_ylim(-65,65)

ax6=fig.add_subplot(336)
bin_width = (np.log10(np.max(df[mask_radio]['EF'])) - np.log10(np.min(df[mask_radio]['EF']))) / num_bins
bins0 = np.arange(np.log10(np.min(df[mask_radio]['EF'])), np.log10(np.max(df[mask_radio]['EF'])) + bin_width, bin_width)
hist, bin_edges = np.histogram(np.log10(df[mask_radio][mask_outside][mask_no]['EF']), bins=bins0)
hist1, bin_edges1 = np.histogram(np.log10(df[mask_radio][mask_outside][mask_yes]['EF']), bins=bins0)
ax6.bar(bin_edges[:-1],100*hist/14, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(5),linewidth=1.3)
ax6.plot(np.linspace(0,1e4,100)*0+np.log10(df[mask_radio][mask_outside][mask_no]['EF']).mean(), np.linspace(0,1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5),label='Mean')


ax6.bar(bin_edges1[:-1],-100*hist1/14, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(1),linewidth=1.3)
ax6.plot(np.linspace(0,-1e4,100)*0+np.log10(df[mask_radio][mask_outside][mask_yes]['EF']).mean(), np.linspace(0,-1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(1),label='Mean')
v_mean = 10**np.log10(df[mask_no][mask_radio][mask_outside]['EF']).mean()

text_str = f'$\\mathbf{{EF}}_{{\\mathbf{{mean}}}}=\\mathbf{{{v_mean:.1f}}}$'
ax6.text(0.4, 0.13, text_str,
         transform=ax6.transAxes,
         color=cmap(5),
         alpha=1,
         fontsize=11,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_yes][mask_radio][mask_outside]['EF']).mean()
text_str = f'$\\mathbf{{EF}}_{{\\mathbf{{mean}}}}=\\mathbf{{{v_mean:.1f}}}$'
ax6.text(0.4, 0.03, text_str,
         transform=ax6.transAxes,
         color=cmap(1),
         alpha=1,
         fontsize=11,
         fontweight='bold')

v_mean = 10**np.log10(df[mask_radio][mask_outside]['EF']).mean()
text_str = f'$\\mathbf{{EF}}_{{\\mathbf{{mean}}}}=\\mathbf{{{v_mean:.1f}}}$'
ax6.text(0.4, 0.23, text_str,
         transform=ax6.transAxes,
         color=smap(1),
         alpha=0.5,
         fontsize=11,
         fontweight='bold')
ax6.set_ylim(-65,65)


ax9=fig.add_subplot(339)
bin_width = (np.log10(np.max(df[mask_radio]['Dur'])) - np.log10(np.min(df[mask_radio]['Dur']))) / num_bins
bins0 = np.arange(np.log10(np.min(df[mask_radio]['Dur'])), np.log10(np.max(df[mask_radio]['Dur'])) + bin_width, bin_width)
hist, bin_edges = np.histogram(np.log10(df[mask_radio][mask_outside][mask_no]['Dur']), bins=bins0)
hist1, bin_edges1 = np.histogram(np.log10(df[mask_radio][mask_outside][mask_yes]['Dur']), bins=bins0)
ax9.bar(bin_edges[:-1],100*hist/14, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(5),linewidth=1.3)
ax9.plot(np.linspace(0,1e4,100)*0+np.log10(df[mask_radio][mask_outside][mask_no]['Dur']).mean(), np.linspace(0,1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5),label='Mean')
ax9.bar(bin_edges1[:-1],-100*hist1/14, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(1),linewidth=1.3)
ax9.plot(np.linspace(0,-1e4,100)*0+np.log10(df[mask_radio][mask_outside][mask_yes]['Dur']).mean(), np.linspace(0,-1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(1),label='Mean')
v_mean = 10**np.log10(df[mask_no][mask_radio][mask_outside]['Dur']).mean()

text_str = f'$\\mathbf{{Dur}}_{{\\mathbf{{mean}}}}=\\mathbf{{{v_mean:.1f}}}$'
ax9.text(0.05, 0.13, text_str,
         transform=ax9.transAxes,
         color=cmap(5),
         alpha=1,
         fontsize=11,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_yes][mask_radio][mask_outside]['Dur']).mean()
text_str = f'$\\mathbf{{Dur}}_{{\\mathbf{{mean}}}}=\\mathbf{{{v_mean:.1f}}}$'
ax9.text(0.05, 0.03, text_str,
         transform=ax9.transAxes,
         color=cmap(1),
         alpha=1,
         fontsize=11,
         fontweight='bold')

v_mean = 10**np.log10(df[mask_radio][mask_outside]['Dur']).mean()
text_str = f'$\\mathbf{{Dur}}_{{\\mathbf{{mean}}}}=\\mathbf{{{v_mean:.1f}}}$'
ax9.text(0.05, 0.23, text_str,
         transform=ax9.transAxes,
         color=smap(1),
         alpha=0.5,
         fontsize=11,
         fontweight='bold')
ax9.set_ylim(-65,65)
ax1.set_title('Single',fontsize=22,fontweight='bold')
ax2.set_title('Multiple',fontsize=22,fontweight='bold')
ax3.set_title('Outside',fontsize=22,fontweight='bold')
ax1.set_xlabel('Starting frequency [MHz]',fontsize=15)
ax1.set_ylabel('Count Rate [%]',fontsize=15)
ax4.set_xlabel('Ending frequency [MHz]',fontsize=15)
ax4.set_ylabel('Count Rate [%]',fontsize=15)
ax7.set_xlabel('Duration [min]',fontsize=15)
ax7.set_ylabel('Count Rate [%]',fontsize=15)

ax2.set_xlabel('Starting frequency [MHz]',fontsize=15)

ax5.set_xlabel('Ending frequency [MHz]',fontsize=15)

ax8.set_xlabel('Duration [min]',fontsize=15)

ax3.set_xlabel('Starting frequency [MHz]',fontsize=15)

ax6.set_xlabel('Ending frequency [MHz]',fontsize=15)

ax9.set_xlabel('Duration [min]',fontsize=15)

for ax in [ax1,ax2, ax3]:
    ax.set_xticks([0.5, 1, 1.5, 2, 2.5])
    ax.set_xticklabels(['$10^{0.5}$', '$10^{1}$', '$10^{1.5}$', '$10^{2}$', '$10^{2.5}$'], fontsize=12)
for ax in [ax4,ax5,ax6]:
    ax.set_xlim(-2, 2.5)
    ax.set_xticks([-1.5,-0.5,0.5,1.5,2.5])
    ax.set_xticklabels(['$10^{-1.5}$', '$10^{-0.5}$', '$10^{0.5}$', '$10^{1.5}$', '$10^{2.5}$'], fontsize=12)
for ax in [ax7,ax8,ax9]:
    ax.set_xlim(0.2, 3.6)
    ax.set_xticks([0.5,1.0,1.5,2.0,2.5,3.0,3.5])
    ax.set_xticklabels(['$10^{0.5}$', '$10^{1.0}$', '$10^{1.5}$', '$10^{2.0}$', '$10^{2.5}$', '$10^{3.0}$', '$10^{3.5}$'], fontsize=12)
yticks = ax1.get_yticks()
custom_labels = [int(abs(label)) for label in yticks]
ax1.set_yticklabels(custom_labels)
ax2.set_yticklabels(custom_labels)
ax3.set_yticklabels(custom_labels)
ax4.set_yticklabels(custom_labels)
ax5.set_yticklabels(custom_labels)
ax6.set_yticklabels(custom_labels)
ax7.set_yticklabels(custom_labels)
ax8.set_yticklabels(custom_labels)
ax9.set_yticklabels(custom_labels)

ax1.grid(axis='y', linestyle='-', alpha=0.5)
ax2.grid(axis='y', linestyle='-', alpha=0.5)
ax3.grid(axis='y', linestyle='-', alpha=0.5)
ax4.grid(axis='y', linestyle='-', alpha=0.5)
ax5.grid(axis='y', linestyle='-', alpha=0.5)
ax6.grid(axis='y', linestyle='-', alpha=0.5)
ax7.grid(axis='y', linestyle='-', alpha=0.5)
ax8.grid(axis='y', linestyle='-', alpha=0.5)
ax9.grid(axis='y', linestyle='-', alpha=0.5)


ax1.text(0.01,1.02,'(a1)',transform=ax1.transAxes,
        color='k',fontsize=14,alpha=1)
ax4.text(0.01,1.02,'(a2)',transform=ax4.transAxes,
        color='k',fontsize=14,alpha=1)
ax7.text(0.01,1.02,'(a3)',transform=ax7.transAxes,
     color='k',fontsize=14,alpha=1)
ax2.text(0.01,1.02,'(b1)',transform=ax2.transAxes,
        color='k',fontsize=14,alpha=1)
ax5.text(0.01,1.02,'(b2)',transform=ax5.transAxes,
        color='k',fontsize=14,alpha=1)
ax8.text(0.01,1.02,'(b3)',transform=ax8.transAxes,
        color='k',fontsize=14,alpha=1)
ax3.text(0.01,1.02,'(c1)',transform=ax3.transAxes,
        color='k',fontsize=14,alpha=1)
ax6.text(0.01,1.02,'(c2)',transform=ax6.transAxes,
        color='k',fontsize=14,alpha=1)
ax9.text(0.01,1.02,'(c3)',transform=ax9.transAxes,
        color='k',fontsize=14,alpha=1)
ax1.legend()
plt.tight_layout()
plt.show()