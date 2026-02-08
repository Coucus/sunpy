import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl
import pandas as pd
import matplotlib.ticker as ticker
cmap = mpl.colormaps["viridis"].resampled(10)
smap = mpl.colormaps["spring"].resampled(10)
df = pd.read_excel('/Users/duan/Desktop/HCSEPDB-test.xlsx')
mask_sep=df['SEP']=='Y'
mask_nosep=df['SEP']=='N'
mask_silence=df['TypeII-Cat']=='no'
mask_radio=df['TypeII-Cat']!='no'
fig = plt.figure(figsize=(9,3),dpi=300)
num_bins=10
ax2 = fig.add_subplot(121)
ax1 = fig.add_subplot(122)
bin_width = (np.log10(2500) - np.log10(500)) / num_bins
bins0 = np.arange(np.log10(500), np.log10(2500) + bin_width, bin_width)
hist, bin_edges = np.histogram(np.log10(df[mask_sep][mask_silence]['CME']), bins=bins0)

hist1, bin_edges1 = np.histogram(np.log10(df[mask_nosep][mask_silence]['CME']), bins=bins0)
print(hist1)
ax1.bar(bin_edges[:-1],-hist, width=bin_width, align='edge', color=cmap(1), alpha=1,
                        label='Halo (No SEP)', facecolor='none', edgecolor=cmap(1))
ax1.plot(np.linspace(0,1e4,100)*0+np.log10(df[mask_nosep][mask_silence]['CME']).mean(), np.linspace(0,1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5),label='Mean')
ax1.plot(np.linspace(0,-1e4,100)*0+np.log10(df[mask_sep][mask_silence]['CME']).mean(), np.linspace(0,-1e4,100) , linestyle='--', alpha=0.8,
                         linewidth=3, color=cmap(1),label='Mean')
'''ax1.plot(np.linspace(-1e4, 1e4, 100) * 0 + np.log10(df[mask_silence]['CME']).mean(), np.linspace(-1e4, 1e4, 100),
                         linestyle='--', alpha=0.4,
                         linewidth=3, color=smap(1),
                         label='Mean')'''
ax1.text(0.6,0.03,'SEPs:{:.0f}'.format(len(df['Lon(deg)'][mask_sep][mask_silence])),transform=ax1.transAxes,
        color=cmap(1),fontsize=11,fontweight='bold',alpha=0.8)
ax1.text(0.01,1.02,'(b)',transform=ax1.transAxes,
        color='k',fontsize=14,alpha=1)
ax2.text(0.01,1.02,'(a)',transform=ax2.transAxes,
        color='k',fontsize=14,alpha=1)
ax1.text(0.6,0.9,'Non-SEPs:{:.0f}'.format(len(df['Lon(deg)'][mask_silence])-len(df['Lon(deg)'][mask_sep][mask_silence])),transform=ax1.transAxes,
        color=cmap(5),fontsize=11,fontweight='bold')

v_mean = 10**np.log10(df[mask_silence]['CME']).mean()
text_str = f'$\\mathbf{{V}}_{{\\mathbf{{mean}}}} = \\mathbf{{{v_mean:.0f}}}$'
ax1.text(0.02, 0.1, text_str,
         transform=ax1.transAxes,
         color=smap(1),
         alpha=0.4,
         fontsize=9,
         fontweight='bold')

v_mean = 10**np.log10(df[mask_silence][mask_sep]['CME']).mean()
text_str = f'$\\mathbf{{V}}_{{\\mathbf{{mean}}}} = \\mathbf{{{v_mean:.0f}}}$'
ax1.text(0.02, 0.2, text_str,
         transform=ax1.transAxes,
         color=cmap(1),
         alpha=0.8,
         fontsize=9,
         fontweight='bold')

v_mean = 10**np.log10(df[mask_silence][mask_nosep]['CME']).mean()
text_str = f'$\\mathbf{{V}}_{{\\mathbf{{mean}}}} = \\mathbf{{{v_mean:.0f}}}$'
ax1.text(0.02, 0.3, text_str,
         transform=ax1.transAxes,
         color=cmap(5),
         fontsize=9,
         fontweight='bold')

ax1.bar(bin_edges1[:-1],hist1, width=bin_width, align='edge',color=cmap(5),alpha=1,
                        label='Halo (SEP)', facecolor='none', edgecolor=cmap(5))


hist, bin_edges = np.histogram(np.log10(df[mask_sep][mask_radio]['CME']), bins=bins0)
print(hist)
hist1, bin_edges1 = np.histogram(np.log10(df[mask_nosep][mask_radio]['CME']), bins=bins0)

ax2.bar(bin_edges[:-1],-hist, width=bin_width, align='edge', color=cmap(1), alpha=1,
                        label='Halo (No SEP)', facecolor='none', edgecolor=cmap(1))
ax2.bar(bin_edges1[:-1],hist1, width=bin_width, align='edge', color=cmap(5), alpha=1,
                        label='Halo (SEP)', facecolor='none', edgecolor=cmap(5))
'''ax2.plot(np.linspace(-1e4, 1e4, 100) * 0 + np.log10(df[mask_radio]['CME']).mean(), np.linspace(-1e4, 1e4, 100),
                         linestyle='--', alpha=0.4,
                         linewidth=3, color=smap(1),
                         label='Mean')'''
ax2.plot(np.linspace(0,1e4,100)*0+np.log10(df[mask_nosep][mask_radio]['CME']).mean(), np.linspace(0,1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5),label='Mean')
ax2.plot(np.linspace(0,-1e4,100)*0+np.log10(df[mask_sep][mask_radio]['CME']).mean(), np.linspace(0,-1e4,100) , linestyle='--', alpha=0.8,
                         linewidth=3, color=cmap(1),label='Mean')
ax2.text(0.6,0.03,'SEPs:{:.0f}'.format(len(df['Lon(deg)'][mask_sep][mask_radio])),transform=ax2.transAxes,
        color=cmap(1),fontsize=11,fontweight='bold',alpha=0.8)
ax2.text(0.6,0.9,'Non-SEPs:{:.0f}'.format(len(df['Lon(deg)'][mask_radio])-len(df['Lon(deg)'][mask_sep][mask_radio])),
         transform=ax2.transAxes,
        color=cmap(5),fontsize=11,fontweight='bold')

v_mean = 10**np.log10(df[mask_radio]['CME']).mean()
text_str = f'$\\mathbf{{V}}_{{\\mathbf{{mean}}}} = \\mathbf{{{v_mean:.0f}}}$'
ax2.text(0.02, 0.1, text_str,
         transform=ax2.transAxes,
         color=smap(1),
         fontsize=9,
         alpha=0.4,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_radio][mask_sep]['CME']).mean()
text_str = f'$\\mathbf{{V}}_{{\\mathbf{{mean}}}} = \\mathbf{{{v_mean:.0f}}}$'
ax2.text(0.02, 0.2, text_str,
         transform=ax2.transAxes,
         color=cmap(1),alpha=0.8,
         fontsize=9,
         fontweight='bold')

v_mean = 10**np.log10(df[mask_radio][mask_nosep]['CME']).mean()
text_str = f'$\\mathbf{{V}}_{{\\mathbf{{mean}}}} = \\mathbf{{{v_mean:.0f}}}$'
ax2.text(0.02, 0.3, text_str,
         transform=ax2.transAxes,
         color=cmap(5),
         fontsize=9,
         fontweight='bold')
ax2.set_ylim(-20,20)
ax1.set_ylim(-20,20)
ax1.set_xlim(2.65,3.5)
ax2.set_xlim(2.65,3.5)
ax1.set_xticks([2.8,3.0,3.2,3.4])
ax1.set_xticklabels(['$10^{2.8}$','$10^{3.0}$','$10^{3.2}$','$10^{3.4}$'])
ax2.set_xticks([2.8,3.0,3.2,3.4])
ax2.set_xticklabels(['$10^{2.8}$','$10^{3.0}$','$10^{3.2}$','$10^{3.4}$'])
ax1.yaxis.set_major_formatter(ticker.FuncFormatter(lambda x, pos: f'{abs(x):.0f}'))
ax2.yaxis.set_major_formatter(ticker.FuncFormatter(lambda x, pos: f'{abs(x):.0f}'))
ax1.set_xlabel('CME speed [km/s]')
ax2.set_xlabel('CME speed [km/s]')
ax2.set_ylabel('Numbers')
ax1.set_title('No-Type II radio burst',fontweight='bold',fontsize=15)
ax2.set_title('Type II radio burst',fontweight='bold',fontsize=15)
ax1.grid(axis='y', linestyle='-', alpha=0.5)
ax2.grid(axis='y', linestyle='-', alpha=0.5)
plt.tight_layout()
plt.show()