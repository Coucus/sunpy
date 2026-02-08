import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl
import pandas as pd

cmap = mpl.colormaps["viridis"].resampled(10)
smap = mpl.colormaps["spring"].resampled(10)
df = pd.read_excel('/Users/duan/Desktop/HCSEPDB-test.xlsx')
mask_sep=df['SEP']=='Y'
mask_nosep=df['SEP']=='N'
mask_silence=df['TypeII-Cat']=='no'
fig = plt.figure(figsize=(11.9,5.5),dpi=200)
num_bins=10
bin_width = (np.log10(2500) - np.log10(500)) / num_bins
bins0 = np.arange(np.log10(500), np.log10(2500) + bin_width, bin_width)
'''hist, bin_edges = np.histogram(np.log10(df[mask_sep][mask_silence]['CME']), bins=bins0)
print(hist)
hist1, bin_edges1 = np.histogram(np.log10(df[mask_nosep][mask_silence]['CME']), bins=bins0)

ax1.bar(bin_edges[:-1],hist, width=bin_width, align='edge', color=cmap(1), alpha=1,
                        label='Halo (No SEP)', facecolor='none', edgecolor=cmap(1))
ax1.plot(np.linspace(0,-1e4,100)*0+np.log10(df[mask_nosep][mask_silence]['CME']).mean(), np.linspace(0,-1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5),label='Mean')
ax1.plot(np.linspace(0,1e4,100)*0+np.log10(df[mask_sep][mask_silence]['CME']).mean(), np.linspace(0,1e4,100) , linestyle='--', alpha=0.9,
                         linewidth=3, color=cmap(1),label='Mean')
ax1.plot(np.linspace(-1e4, 1e4, 100) * 0 + np.log10(df[mask_silence]['CME']).mean(), np.linspace(-1e4, 1e4, 100),
                         linestyle='--', alpha=0.4,
                         linewidth=3, color=smap(1),
                         label='Mean')
ax1.text(0.6,0.9,'SEPs:{:.0f}'.format(len(df['Lon(deg)'][mask_sep][mask_silence])),transform=ax1.transAxes,
        color=cmap(1),fontsize=11,fontweight='bold',alpha=0.9)
ax1.text(0.38,0.03,'Non-SEPs:{:.0f}'.format(len(df['Lon(deg)'][mask_silence])-len(df['Lon(deg)'][mask_sep][mask_silence])),transform=ax1.transAxes,
        color=cmap(5),fontsize=11,fontweight='bold')
ax1.text(0.82,0.9,'({:.0f}%)'.format(100*len(df['Lon(deg)'][mask_sep][mask_silence])/len(df['Lon(deg)'][mask_silence])),transform=ax1.transAxes,
        color=cmap(1),fontsize=11,fontweight='bold',alpha=0.9)
ax1.text(0.8,0.03,'({:.0f}%)'.format(100-100*len(df['Lon(deg)'][mask_sep][mask_silence])/len(df['Lon(deg)'][mask_silence])),transform=ax1.transAxes,
        color=cmap(5),fontsize=11,fontweight='bold')

v_mean = 10**np.log10(df[mask_silence]['CME']).mean()
text_str = f'$\\mathbf{{V}}_{{\\mathbf{{mean}}}} = \\mathbf{{{v_mean:.0f}}}$'
ax1.text(0.45, 0.8, text_str,
         transform=ax1.transAxes,
         color=smap(1),
         alpha=0.4,
         fontsize=9,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_silence][mask_sep]['CME']).mean()
text_str = f'$\\mathbf{{V}}_{{\\mathbf{{mean}}}} = \\mathbf{{{v_mean:.0f}}}$'
ax1.text(0.45, 0.7, text_str,
         transform=ax1.transAxes,
         color=cmap(1),alpha=0.8,
         fontsize=9,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_silence][mask_nosep]['CME']).mean()
text_str = f'$\\mathbf{{V}}_{{\\mathbf{{mean}}}} = \\mathbf{{{v_mean:.0f}}}$'
ax1.text(0.45, 0.6, text_str,
         transform=ax1.transAxes,
         color=cmap(5),
         fontsize=9,
         fontweight='bold')

ax1.bar(bin_edges1[:-1],-hist1, width=bin_width, align='edge',color=cmap(5),alpha=1,
                        label='Halo (SEP)', facecolor='none', edgecolor=cmap(5))
ax1.set_ylim(-12,12)
'''

mask_silence=df['TypeII-Cat']=='m-only'
ax2 = fig.add_subplot(231)
#bin_width = (np.log10(df[mask_silence]['CME'].max()) - np.log10(df[mask_silence]['CME'].min())) / num_bins
#bins0 = np.arange(np.log10(df[mask_silence]['CME'].min()), np.log10(df[mask_silence]['CME'].max()) + bin_width, bin_width)
hist, bin_edges = np.histogram(np.log10(df[mask_sep][mask_silence]['CME']), bins=bins0)
m_only=len(df[mask_silence][mask_sep])
CME_mean=np.array([])
CME_mean = np.append(CME_mean, df[mask_silence & mask_sep]['CME'].mean())
print(hist)
hist1, bin_edges1 = np.histogram(np.log10(df[mask_nosep][mask_silence]['CME']), bins=bins0)
ax2.bar(bin_edges[:-1],-hist, width=bin_width, align='edge',color=cmap(1),alpha=1, facecolor='none', edgecolor=cmap(1),label='SEP')
ax2.plot(np.linspace(0,1e4,100)*0+np.log10(df[mask_nosep][mask_silence]['CME']).mean(), np.linspace(0,1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5))
ax2.plot(np.linspace(0,-1e4,100)*0+np.log10(df[mask_sep][mask_silence]['CME']).mean(), np.linspace(0,-1e4,100) , linestyle='--', alpha=0.8,
                         linewidth=3, color=cmap(1))
'''ax2.plot(np.linspace(-1e4, 1e4, 100) * 0 + np.log10(df[mask_silence]['CME']).mean(), np.linspace(-1e4, 1e4, 100),
                         linestyle='--', alpha=0.4,
                         linewidth=3, color=smap(1),
                         label='Mean')'''
ax2.bar(bin_edges1[:-1],hist1, width=bin_width, align='edge',color=cmap(5),alpha=1, facecolor='none', edgecolor=cmap(5),label='Non-SEP')
ax2.set_ylim(-12,12)
v_mean = 10**np.log10(df[mask_silence]['CME']).mean()
text_str = f'$\\mathbf{{V}}_{{\\mathbf{{mean}}}} = \\mathbf{{{v_mean:.0f}}}$'
ax2.text(0.1, 0.3, text_str,
         transform=ax2.transAxes,
         color=smap(1),
         alpha=0.4,
         fontsize=9,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_silence][mask_sep]['CME']).mean()
text_str = f'$\\mathbf{{V}}_{{\\mathbf{{mean}}}} = \\mathbf{{{v_mean:.0f}}}$'
ax2.text(0.1, 0.2, text_str,
         transform=ax2.transAxes,
         color=cmap(1),alpha=0.8,
         fontsize=9,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_silence][mask_nosep]['CME']).mean()
text_str = f'$\\mathbf{{V}}_{{\\mathbf{{mean}}}} = \\mathbf{{{v_mean:.0f}}}$'
ax2.text(0.1, 0.1, text_str,
         transform=ax2.transAxes,
         color=cmap(5),
         fontsize=9,
         fontweight='bold')
ax2.text(0.6,0.03,'SEPs:{:.0f}'.format(len(df['Lon(deg)'][mask_sep][mask_silence])),transform=ax2.transAxes,
        color=cmap(1),fontsize=11,fontweight='bold',alpha=0.8,)
ax2.text(0.6,0.9,'Non-SEPs:{:.0f}'.format(len(df['Lon(deg)'][mask_silence])-len(df['Lon(deg)'][mask_sep][mask_silence])),
         transform=ax2.transAxes,
        color=cmap(5),fontsize=11,fontweight='bold')
'''ax2.text(0.82,0.9,'({:.0f}%)'.format(100*len(df['Lon(deg)'][mask_sep][mask_silence])/len(df['Lon(deg)'][mask_silence])),transform=ax2.transAxes,
        color=cmap(1),fontsize=11,fontweight='bold',alpha=0.8,)
ax2.text(0.8,0.03,'({:.0f}%)'.format(100-100*len(df['Lon(deg)'][mask_sep][mask_silence])/len(df['Lon(deg)'][mask_silence])),transform=ax2.transAxes,
        color=cmap(5),fontsize=11,fontweight='bold')'''
mask_silence=df['TypeII-Cat']=='DH-only'
ax3 = fig.add_subplot(232)
#bin_width = (np.log10(df[mask_silence]['CME'].max()) - np.log10(df[mask_silence]['CME'].min())) / num_bins
#bins0 = np.arange(np.log10(df[mask_silence]['CME'].min()), np.log10(df[mask_silence]['CME'].max()) + bin_width, bin_width)
hist, bin_edges = np.histogram(np.log10(df[mask_sep][mask_silence]['CME']), bins=bins0)
DH_only=len(df[mask_silence][mask_sep])
CME_mean = np.append(CME_mean, df[mask_silence & mask_sep]['CME'].mean())
hist1, bin_edges1 = np.histogram(np.log10(df[mask_nosep][mask_silence]['CME']), bins=bins0)

ax3.bar(bin_edges[:-1],-hist, width=bin_width, align='edge', color=cmap(1), alpha=1, facecolor='none', edgecolor=cmap(1))
#ax3.plot(np.linspace(0,-1e4,100)*0+np.log10(df[mask_nosep][mask_silence]['CME']).mean(), np.linspace(0,-1e4,100) , linestyle='--', alpha=1,
                        # linewidth=3, color=cmap(5),label='Mean')
ax3.plot(np.linspace(0,1e4,100)*0+np.log10(df[mask_nosep][mask_silence]['CME']).mean(), np.linspace(0,1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5),label='Mean')
ax3.plot(np.linspace(0,-1e4,100)*0+np.log10(df[mask_sep][mask_silence]['CME']).mean(), np.linspace(0,-1e4,100) , linestyle='--', alpha=0.8,
                         linewidth=3, color=cmap(1),label='Mean')
'''ax3.plot(np.linspace(-1e4, 1e4, 100) * 0 + np.log10(df[mask_silence]['CME']).mean(), np.linspace(-1e4, 1e4, 100),
                         linestyle='--', alpha=0.4,
                         linewidth=3, color=smap(1),
                         label='Mean')'''
v_mean = 10**np.log10(df[mask_silence]['CME']).mean()
text_str = f'$\\mathbf{{V}}_{{\\mathbf{{mean}}}} = \\mathbf{{{v_mean:.0f}}}$'
ax3.text(0.1, 0.3, text_str,
         transform=ax3.transAxes,
         color=smap(1),
         alpha=0.4,
         fontsize=9,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_silence][mask_sep]['CME']).mean()
text_str = f'$\\mathbf{{V}}_{{\\mathbf{{mean}}}} = \\mathbf{{{v_mean:.0f}}}$'
ax3.text(0.1, 0.2, text_str,
         transform=ax3.transAxes,
         color=cmap(1),
         fontsize=9,
         fontweight='bold',alpha=0.8,)
v_mean = 10**np.log10(df[mask_silence][mask_nosep]['CME']).mean()
text_str = f'$\\mathbf{{V}}_{{\\mathbf{{mean}}}} = \\mathbf{{{v_mean:.0f}}}$'
ax3.text(0.1, 0.1, text_str,
         transform=ax3.transAxes,
         color=cmap(5),
         alpha=1,
         fontsize=9,
         fontweight='bold')
'''ax3.text(0.82,0.9,'({:.0f}%)'.format(100*len(df['Lon(deg)'][mask_sep][mask_silence])/len(df['Lon(deg)'][mask_silence])),transform=ax3.transAxes,alpha=0.8,
        color=cmap(1),fontsize=11,fontweight='bold')
ax3.text(0.8,0.03,'({:.0f}%)'.format(100-100*len(df['Lon(deg)'][mask_sep][mask_silence])/len(df['Lon(deg)'][mask_silence])),transform=ax3.transAxes,
        color=cmap(5),fontsize=11,fontweight='bold')'''
ax3.bar(bin_edges1[:-1],hist1, width=bin_width, align='edge',color=cmap(5),alpha=1, facecolor='none', edgecolor=cmap(5))
ax3.set_ylim(-12,12)

ax3.text(0.6,0.03,'SEPs:{:.0f}'.format(len(df['Lon(deg)'][mask_sep][mask_silence])),transform=ax3.transAxes,
        color=cmap(1),fontsize=11,fontweight='bold',alpha=0.8,)
ax3.text(0.6,0.9,'Non-SEPs:{:.0f}'.format(len(df['Lon(deg)'][mask_silence])-len(df['Lon(deg)'][mask_sep][mask_silence])),
         transform=ax3.transAxes,
        color=cmap(5),fontsize=11,fontweight='bold')
mask_silence=df['TypeII-Cat']=='m-DH'
m_DH=len(df[mask_silence][mask_sep])
CME_mean = np.append(CME_mean, df[mask_silence & mask_sep]['CME'].mean())
ax4 = fig.add_subplot(233)
#bin_width = (np.log10(df[mask_silence]['CME'].max()) - np.log10(df[mask_silence]['CME'].min())) / num_bins
#bins0 = np.arange(np.log10(df[mask_silence]['CME'].min()), np.log10(df[mask_silence]['CME'].max()) + bin_width, bin_width)
hist, bin_edges = np.histogram(np.log10(df[mask_sep][mask_silence]['CME']), bins=bins0)
m_=len(df[mask_silence][mask_sep])
hist1, bin_edges1 = np.histogram(np.log10(df[mask_nosep][mask_silence]['CME']), bins=bins0)

ax4.bar(bin_edges[:-1],-hist, width=bin_width, align='edge', color=cmap(1), alpha=1, facecolor='none', edgecolor=cmap(1))
#ax4.plot(np.linspace(0,-1e4,100)*0+np.log10(df[mask_nosep][mask_silence]['CME']).mean(), np.linspace(0,-1e4,100) , linestyle='--', alpha=1,
                         #linewidth=3, color=cmap(5),label='Mean')
ax4.plot(np.linspace(0,1e4,100)*0+np.log10(df[mask_nosep][mask_silence]['CME']).mean(), np.linspace(0,1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5),label='Mean')
ax4.plot(np.linspace(0,-1e4,100)*0+np.log10(df[mask_sep][mask_silence]['CME']).mean(), np.linspace(0,-1e4,100) , linestyle='--', alpha=0.8,
                         linewidth=3, color=cmap(1),label='Mean')
'''ax4.plot(np.linspace(-1e4, 1e4, 100) * 0 + np.log10(df[mask_silence]['CME']).mean(), np.linspace(-1e4, 1e4, 100),
                         linestyle='--', alpha=0.4,
                         linewidth=3, color=smap(1),
                         label='Mean')'''
'''ax4.text(0.82,0.9,'({:.0f}%)'.format(100*len(df['Lon(deg)'][mask_sep][mask_silence])/len(df['Lon(deg)'][mask_silence])),transform=ax4.transAxes,
        color=cmap(1),fontsize=11,fontweight='bold',alpha=0.8,)
ax4.text(0.8,0.03,'({:.0f}%)'.format(100-100*len(df['Lon(deg)'][mask_sep][mask_silence])/len(df['Lon(deg)'][mask_silence])),transform=ax4.transAxes,
        color=cmap(5),fontsize=11,fontweight='bold')'''
ax4.text(0.6,0.03,'SEPs:{:.0f}'.format(len(df['Lon(deg)'][mask_sep][mask_silence])),transform=ax4.transAxes,
        color=cmap(1),fontsize=11,fontweight='bold',alpha=0.8,)
ax4.text(0.6,0.9,'Non-SEPs:{:.0f}'.format(len(df['Lon(deg)'][mask_silence])-len(df['Lon(deg)'][mask_sep][mask_silence])),
         transform=ax4.transAxes,
        color=cmap(5),fontsize=11,fontweight='bold')
ax4.bar(bin_edges1[:-1],hist1, width=bin_width, align='edge',color=cmap(5),alpha=1, facecolor='none', edgecolor=cmap(5))
ax4.set_ylim(-12,12)
v_mean = 10**np.log10(df[mask_silence]['CME']).mean()
text_str = f'$\\mathbf{{V}}_{{\\mathbf{{mean}}}} = \\mathbf{{{v_mean:.0f}}}$'
ax4.text(0.02, 0.3, text_str,
         transform=ax4.transAxes,
         color=smap(1),
         alpha=0.4,
         fontsize=9,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_silence][mask_sep]['CME']).mean()
text_str = f'$\\mathbf{{V}}_{{\\mathbf{{mean}}}} = \\mathbf{{{v_mean:.0f}}}$'
ax4.text(0.02, 0.2, text_str,
         transform=ax4.transAxes,
         color=cmap(1),alpha=0.8,
         fontsize=9,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_silence][mask_nosep]['CME']).mean()
text_str = f'$\\mathbf{{V}}_{{\\mathbf{{mean}}}} = \\mathbf{{{v_mean:.0f}}}$'
ax4.text(0.02, 0.1, text_str,
         transform=ax4.transAxes,
         color=cmap(5),
         alpha=1,
         fontsize=9,
         fontweight='bold')
mask_silence=df['TypeII-Cat']=='DH-km'
ax5 = fig.add_subplot(234)
#bin_width = (np.log10(df[mask_silence]['CME'].max()) - np.log10(df[mask_silence]['CME'].min())) / num_bins
#bins0 = np.arange(np.log10(df[mask_silence]['CME'].min()), np.log10(df[mask_silence]['CME'].max()) + bin_width, bin_width)
hist, bin_edges = np.histogram(np.log10(df[mask_sep][mask_silence]['CME']), bins=bins0)
DH_km=len(df[mask_silence][mask_sep])
CME_mean = np.append(CME_mean, df[mask_silence & mask_sep]['CME'].mean())
hist1, bin_edges1 = np.histogram(np.log10(df[mask_nosep][mask_silence]['CME']), bins=bins0)
'''ax5.text(0.82,0.9,'({:.0f}%)'.format(100*len(df['Lon(deg)'][mask_sep][mask_silence])/len(df['Lon(deg)'][mask_silence])),transform=ax5.transAxes,
        color=cmap(1),fontsize=11,fontweight='bold',alpha=0.8,)
ax5.text(0.8,0.03,'({:.0f}%)'.format(100-100*len(df['Lon(deg)'][mask_sep][mask_silence])/len(df['Lon(deg)'][mask_silence])),transform=ax5.transAxes,
        color=cmap(5),fontsize=11,fontweight='bold')'''
ax5.bar(bin_edges[:-1],-hist, width=bin_width, align='edge', color=cmap(1), alpha=1, facecolor='none', edgecolor=cmap(1))
#ax5.plot(np.linspace(0,-1e4,100)*0+np.log10(df[mask_nosep][mask_silence]['CME']).mean(), np.linspace(0,-1e4,100) , linestyle='--', alpha=1,
                         #linewidth=3, color=cmap(5),label='Mean')
ax5.plot(np.linspace(0,1e4,100)*0+np.log10(df[mask_nosep][mask_silence]['CME']).mean(), np.linspace(0,1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5),label='Mean')
ax5.plot(np.linspace(0,-1e4,100)*0+np.log10(df[mask_sep][mask_silence]['CME']).mean(), np.linspace(0,-1e4,100) , linestyle='--', alpha=0.8,
                         linewidth=3, color=cmap(1),label='Mean')
'''ax5.plot(np.linspace(-1e4, 1e4, 100) * 0 + np.log10(df[mask_silence]['CME']).mean(), np.linspace(-1e4, 1e4, 100),
                         linestyle='--', alpha=0.4,
                         linewidth=3, color=smap(1),
                         label='Mean')'''
ax5.bar(bin_edges1[:-1],hist1, width=bin_width, align='edge',color=cmap(5),alpha=1, facecolor='none', edgecolor=cmap(5))
ax5.set_ylim(-12,12)
v_mean = 10**np.log10(df[mask_silence]['CME']).mean()
text_str = f'$\\mathbf{{V}}_{{\\mathbf{{mean}}}} = \\mathbf{{{v_mean:.0f}}}$'
ax5.text(0.02, 0.8, text_str,
         transform=ax5.transAxes,
         color=smap(1),
         alpha=0.4,
         fontsize=9,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_silence][mask_sep]['CME']).mean()
text_str = f'$\\mathbf{{V}}_{{\\mathbf{{mean}}}} = \\mathbf{{{v_mean:.0f}}}$'
ax5.text(0.02, 0.7, text_str,
         transform=ax5.transAxes,
         color=cmap(1),
         fontsize=9,alpha=0.8,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_silence][mask_nosep]['CME']).mean()
text_str = f'$\\mathbf{{V}}_{{\\mathbf{{mean}}}} = \\mathbf{{{v_mean:.0f}}}$'
ax5.text(0.02, 0.6, text_str,
         transform=ax5.transAxes,
         color=cmap(5),
         alpha=1,
         fontsize=9,
         fontweight='bold')
ax5.text(0.2,0.03,'SEPs:{:.0f}'.format(len(df['Lon(deg)'][mask_sep][mask_silence])),transform=ax5.transAxes,
        color=cmap(1),fontsize=11,fontweight='bold',alpha=0.8,)
ax5.text(0.1,0.9,'Non-SEPs:{:.0f}'.format(len(df['Lon(deg)'][mask_silence])-len(df['Lon(deg)'][mask_sep][mask_silence])),
         transform=ax5.transAxes,
        color=cmap(5),fontsize=11,fontweight='bold')
mask_silence=df['TypeII-Cat']=='m-DH-km'
ax6 = fig.add_subplot(235)
m_DH_km=len(df[mask_silence][mask_sep])
CME_mean = np.append(CME_mean, df[mask_silence & mask_sep]['CME'].mean())
#bin_width = (np.log10(df[mask_silence]['CME'].max()) - np.log10(df[mask_silence]['CME'].min())) / num_bins
#bins0 = np.arange(np.log10(df[mask_silence]['CME'].min()), np.log10(df[mask_silence]['CME'].max()) + bin_width, bin_width)
hist, bin_edges = np.histogram(np.log10(df[mask_sep][mask_silence]['CME']), bins=bins0)
print(hist)
hist1, bin_edges1 = np.histogram(np.log10(df[mask_nosep][mask_silence]['CME']), bins=bins0)
#ax6.text(0.82,0.9,'({:.0f}%)'.format(100*len(df['Lon(deg)'][mask_sep][mask_silence])/len(df['Lon(deg)'][mask_silence])),transform=ax6.transAxes,
        ##color=cmap(1),fontsize=11,fontweight='bold',alpha=0.8,)
#ax6.text(0.8,0.03,'({:.0f}%)'.format(100-100*len(df['Lon(deg)'][mask_sep][mask_silence])/len(df['Lon(deg)'][mask_silence])),transform=ax6.transAxes,
        #color=cmap(5),fontsize=11,fontweight='bold')
ax6.bar(bin_edges[:-1],-hist, width=bin_width, align='edge', color=cmap(1), alpha=1, facecolor='none', edgecolor=cmap(1))
#ax6.plot(np.linspace(0,-1e4,100)*0+np.log10(df[mask_nosep][mask_silence]['CME']).mean(), np.linspace(0,-1e4,100) , linestyle='--', alpha=1,
                         #linewidth=3, color=cmap(5),label='Mean')
ax6.plot(np.linspace(0,1e4,100)*0+np.log10(df[mask_nosep][mask_silence]['CME']).mean(), np.linspace(0,1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5),label='Mean')
ax6.plot(np.linspace(0,-1e4,100)*0+np.log10(df[mask_sep][mask_silence]['CME']).mean(), np.linspace(0,-1e4,100) , linestyle='--', alpha=0.8,
                         linewidth=3, color=cmap(1),label='Mean')
'''ax6.plot(np.linspace(-1e4, 1e4, 100) * 0 + np.log10(df[mask_silence]['CME']).mean(), np.linspace(-1e4, 1e4, 100),
                         linestyle='--', alpha=0.4,
                         linewidth=3, color=smap(1),
                         label='Mean')'''
v_mean = 10**np.log10(df[mask_silence]['CME']).mean()
text_str = f'$\\mathbf{{V}}_{{\\mathbf{{mean}}}} = \\mathbf{{{v_mean:.0f}}}$'
ax6.text(0.6, 0.8, text_str,
         transform=ax6.transAxes,
         color=smap(1),
         alpha=0.4,
         fontsize=9,
         fontweight='bold')
v_mean = 10**np.log10(df[mask_silence][mask_sep]['CME']).mean()
text_str = f'$\\mathbf{{V}}_{{\\mathbf{{mean}}}} = \\mathbf{{{v_mean:.0f}}}$'
ax6.text(0.6, 0.7, text_str,
         transform=ax6.transAxes,
         color=cmap(1),
         fontsize=9,
         fontweight='bold',alpha=0.8,)
v_mean = 10**np.log10(df[mask_silence][mask_nosep]['CME']).mean()
text_str = f'$\\mathbf{{V}}_{{\\mathbf{{mean}}}} = \\mathbf{{{v_mean:.0f}}}$'
ax6.text(0.6, 0.6, text_str,
         transform=ax6.transAxes,
         color=cmap(5),
         alpha=1,
         fontsize=9,
         fontweight='bold')
ax6.text(0.2,0.03,'SEPs:{:.0f}'.format(len(df['Lon(deg)'][mask_sep][mask_silence])),transform=ax6.transAxes,
        color=cmap(1),fontsize=11,fontweight='bold',alpha=0.8,)
ax6.text(0.02,0.9,'Non-SEPs:{:.0f}'.format(len(df['Lon(deg)'][mask_silence])-len(df['Lon(deg)'][mask_sep][mask_silence])),
         transform=ax6.transAxes,
        color=cmap(5),fontsize=11,fontweight='bold')
ax6.bar(bin_edges1[:-1],hist1, width=bin_width, align='edge',color=cmap(5),alpha=1, facecolor='none', edgecolor=cmap(5))
ax6.set_ylim(-12,12)

ax7=fig.add_subplot(236)
labels = ['m-only', 'DH-only','m-DH','DH-km','m-DH-km']

ax7.bar(labels[0], m_only, color=cmap(1),alpha=1,facecolor='none',edgecolor=cmap(1),width=1.0,label='SEP Numbers')
ax7.bar(labels[1], DH_only, color=cmap(1),alpha=1,facecolor='none',edgecolor=cmap(1),width=1.0)
ax7.bar(labels[2], m_DH, color=cmap(1),alpha=1,facecolor='none',edgecolor=cmap(1),width=1.0)
ax7.bar(labels[3], DH_km, color=cmap(1),alpha=1,facecolor='none',edgecolor=cmap(1),width=1.0)
ax7.bar(labels[4], m_DH_km, color=cmap(1),alpha=1,facecolor='none',edgecolor=cmap(1),width=1.0)
ax8=ax7.twinx()
ax7.set_xticklabels(labels, fontsize=9)
ax8.yaxis.set_major_locator(plt.NullLocator())
ax8.plot(labels, CME_mean, color=cmap(1),alpha=1,linewidth=1,label='CME speed',marker='o')
ax8.set_yticks([10**3,10**(3.1),10**(3.2)])
ax8.set_yticklabels(['$10^{3.0}$','$10^{3.1}$','$10^{3.2}$'])
ax7.legend(loc=[0.02,0.85],frameon=False)
ax8.legend(loc=[0.02,0.75],frameon=False)
ax7.grid(True,alpha=0.3, axis='y')

print(CME_mean)
yticks = ax2.get_yticks()
custom_labels = [int(abs(label)) for label in yticks]

ax2.set_yticklabels(custom_labels)
ax3.set_yticklabels(custom_labels)
ax4.set_yticklabels(custom_labels)
ax5.set_yticklabels(custom_labels)
ax6.set_yticklabels(custom_labels)

'''ax2.tick_params(axis='y',labelleft=False)
ax3.tick_params(axis='y',labelleft=False)
ax5.tick_params(axis='y',labelleft=False)
ax6.tick_params(axis='y',labelleft=False)'''



ax2.set_title('m-only',fontweight='bold')
ax3.set_title('DH-only',fontweight='bold')
ax4.set_title('m-DH',fontweight='bold')
ax5.set_title('DH-km',fontweight='bold')
ax6.set_title('m-DH-km',fontweight='bold')
ax7.set_title('Association with type II',fontweight='bold')
ax2.set_ylabel('Numbers')
ax5.set_ylabel('Numbers')
ax3.set_ylabel('Numbers')
ax4.set_ylabel('Numbers')
ax6.set_ylabel('Numbers')
ax7.set_ylabel('Numbers')
ax8.set_ylabel('CME speed [km/s]')

ax2.set_xlabel('CME speed [km/s]')
ax3.set_xlabel('CME speed [km/s]')
ax4.set_xlabel('CME speed [km/s]')
ax5.set_xlabel('CME speed [km/s]')
ax6.set_xlabel('CME speed [km/s]')
ax2.set_xticks([2.8,3.0,3.2,3.4])
ax2.set_xticklabels(['$10^{2.8}$','$10^{3.0}$','$10^{3.2}$','$10^{3.4}$'])
ax3.set_xticks([2.8,3.0,3.2,3.4])
ax3.set_xticklabels(['$10^{2.8}$','$10^{3.0}$','$10^{3.2}$','$10^{3.4}$'])
ax4.set_xticks([2.8,3.0,3.2,3.4])
ax4.set_xticklabels(['$10^{2.8}$','$10^{3.0}$','$10^{3.2}$','$10^{3.4}$'])
ax5.set_xticks([2.8,3.0,3.2,3.4])
ax5.set_xticklabels(['$10^{2.8}$','$10^{3.0}$','$10^{3.2}$','$10^{3.4}$'])
ax6.set_xticks([2.8,3.0,3.2,3.4])
ax6.set_xticklabels(['$10^{2.8}$','$10^{3.0}$','$10^{3.2}$','$10^{3.4}$'])


ax2.grid(True, axis='y',linestyle='-', alpha=0.3)
ax3.grid(True, axis='y',linestyle='-', alpha=0.3)
ax4.grid(True, axis='y',linestyle='-', alpha=0.3)
ax5.grid(True, axis='y',linestyle='-', alpha=0.3)
ax6.grid(True, axis='y',linestyle='-', alpha=0.3)

ax7.text(0.01,1.02,'(f)',transform=ax7.transAxes,
        color='k',fontsize=14,alpha=1)
ax4.text(0.01,1.02,'(c)',transform=ax4.transAxes,
        color='k',fontsize=14,alpha=1)
ax2.text(0.01,1.02,'(a)',transform=ax2.transAxes,
     color='k',fontsize=14,alpha=1)
ax5.text(0.01,1.02,'(d)',transform=ax5.transAxes,
        color='k',fontsize=14,alpha=1)
ax3.text(0.01,1.02,'(b)',transform=ax3.transAxes,
        color='k',fontsize=14,alpha=1)
ax6.text(0.01,1.02,'(e)',transform=ax6.transAxes,
        color='k',fontsize=14,alpha=1)

plt.tight_layout()
plt.show()