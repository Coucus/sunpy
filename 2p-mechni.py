import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import matplotlib as mpl
from matplotlib import ticker
from scipy.stats import pearsonr
cmap = mpl.colormaps["viridis"].resampled(10)
smap = mpl.colormaps["RdBu"].resampled(10)
file_path = '/Users/duan/Desktop/数据/Single.xlsx'
data = pd.read_excel(file_path, sheet_name='Sheet1')
p1 = data['Spectral']
CME_s=data['CME']
mask_slow_s = (data['CME'] > 500) & (data['CME'] < 1000)
mask_medium_s = (data['CME'] > 1000) & (data['CME'] < 1500)
mask_fast_s = (data['CME'] > 1500)
EF_s=data['II-e']
SF_s=data['II-s']
# 2. 读 Multiple 数据 ---------------------------------------------------------
file_path2 = '/Users/duan/Desktop/数据/Multiple.xlsx'
data2 = pd.read_excel(file_path2, sheet_name='Sheet1')
CME_m=data2['CME']
p2 = data2['Spectral']
mask_slow_m = (data2['CME'] > 500) & (data2['CME'] < 1000)
mask_medium_m = (data2['CME'] > 1000) & (data2['CME'] < 1500)
mask_fast_m = (data2['CME'] > 1500)
EF_m=data2['II-e']
SF_m=data2['II-s']
file_path3 = '/Users/duan/Desktop/数据/Outside.xlsx'
data3 = pd.read_excel(file_path3, sheet_name='Sheet1')
CME_o=data3['CME']
mask_slow_o = (data3['CME'] > 500) & (data3['CME'] < 1000)
mask_medium_o = (data3['CME'] > 1000) & (data3['CME'] < 1500)
mask_fast_o = (data3['CME'] > 1500)
p3 = data3['Spectral']
EF_o=data3['II-e']
SF_o=data3['II-s']
file_path = '/Users/duan/Desktop/数据/Single.xlsx'
data = pd.read_excel(file_path, sheet_name='Sheet2')
e1 = data['Spectral']

# 2. 读 Multiple 数据 ---------------------------------------------------------
file_path2 = '/Users/duan/Desktop/数据/Multiple.xlsx'
data2 = pd.read_excel(file_path2, sheet_name='Sheet2')

e2 = data2['Spectral']

file_path3 = '/Users/duan/Desktop/数据/Outside.xlsx'
data3 = pd.read_excel(file_path3, sheet_name='Sheet2')

e3 = data3['Spectral']
fig=plt.figure(figsize=(8,5),dpi=200)

ax1=fig.add_subplot(231)
ax2=fig.add_subplot(232)
ax3=fig.add_subplot(233)
ax4=fig.add_subplot(234)
ax5=fig.add_subplot(235)
ax6=fig.add_subplot(236)
all_p = pd.concat([p1, p2, p3])
all_e = pd.concat([e1, e2, e3])
all_II_s = pd.concat([SF_s, SF_m, SF_o])
all_II_e = pd.concat([EF_s, EF_m, EF_o])
all_CME = pd.concat([CME_s, CME_m, CME_o])


ax1.scatter(data['Flux'][mask_slow_s], p1[mask_slow_s],facecolor='none',ec=smap(0.1),s=70,linewidths=1.5)
ax2.scatter(data['Flux'][mask_medium_s], p1[mask_medium_s],s=100,linewidths=1.5,marker='o',ec=smap(0.1),facecolor='none')
ax3.scatter(data['Flux'][mask_fast_s], p1[mask_fast_s],s=100,linewidths=1.5,marker='o',ec=smap(0.1),facecolor='none')
ax4.scatter(data['Flux'][mask_slow_s], e1[mask_slow_s],facecolor='none',ec=smap(8),s=70,linewidths=1.5)
ax5.scatter(data['Flux'][mask_medium_s], e1[mask_medium_s],s=100,linewidths=1.5,marker='o',ec=smap(8),facecolor='none')
ax6.scatter(data['Flux'][mask_fast_s], e1[mask_fast_s],s=100,linewidths=1.5,marker='o',ec=smap(8),facecolor='none')
#corr, p = pearsonr(all_p, all_CME)

'''ax1.text(0.05,0.9, 'r = %.2f' % corr, transform=ax1.transAxes,fontweight='bold')
ax1.text(0.05,0.8, 'p = %.2f' % p, transform=ax1.transAxes,fontweight='bold')
ax2.scatter(SF_s, p1,facecolor='none',ec=smap(0.1),s=70,linewidths=1.5)
ax2.scatter(SF_m, p2,c=smap(0.1),s=100,linewidths=1.5,marker='x')
ax2.scatter(SF_o, p3,c=smap(0.1),s=100,linewidths=1.5,marker='+')
corr, p = pearsonr(all_p, all_II_s)
ax2.text(0.05,0.9, 'r = %.2f' % corr, transform=ax2.transAxes,fontweight='bold')
ax2.text(0.05,0.8, 'p = %.2f' % p, transform=ax2.transAxes,fontweight='bold')
ax3.scatter(EF_s, p1,facecolor='none',ec=smap(0.1),s=70,linewidths=1.5)
ax3.scatter(EF_m, p2,c=smap(0.1),s=100,linewidths=1.5,marker='x')
ax3.scatter(EF_o, p3,c=smap(0.1),s=100,linewidths=1.5,marker='+')
corr, p = pearsonr(all_p, all_II_e)
ax3.text(0.05,0.9, 'r = %.2f' % corr, transform=ax3.transAxes,fontweight='bold')
ax3.text(0.05,0.8, 'p = %.2f' % p, transform=ax3.transAxes,fontweight='bold')
ax4.scatter(CME_s, e1,facecolor='none',ec=smap(8),s=70,linewidths=1.5)
ax4.scatter(CME_m, e2,c=smap(8),s=100,linewidths=1.5,marker='x')
ax4.scatter(CME_o, e3,c=smap(8),s=100,linewidths=1.5,marker='+')
corr, p = pearsonr(all_e, all_CME)
ax4.text(0.6,0.15, 'r = %.2f' % corr, transform=ax4.transAxes,fontweight='bold')
ax4.text(0.6,0.05, 'p = %.2f' % p, transform=ax4.transAxes,fontweight='bold')
ax5.scatter(SF_s, e1,facecolor='none',ec=smap(8),s=70,linewidths=1.5)
ax5.scatter(SF_m, e2,c=smap(8),s=100,linewidths=1.5,marker='x')
ax5.scatter(SF_o, e3,c=smap(8),s=100,linewidths=1.5,marker='+')
corr, p = pearsonr(all_e, all_II_e)
ax5.text(0.6,0.15, 'r = %.2f' % corr, transform=ax5.transAxes,fontweight='bold')
ax5.text(0.6,0.05, 'p = %.2f' % p, transform=ax5.transAxes,fontweight='bold')
ax6.scatter(EF_s, e1,facecolor='none',ec=smap(8),s=70,linewidths=1.5)
ax6.scatter(EF_m, e2,c=smap(8),s=100,linewidths=1.5,marker='x')
ax6.scatter(EF_o, e3,c=smap(8),s=100,linewidths=1.5,marker='+')
corr, p = pearsonr(all_e, all_II_s)
ax6.text(0.6,0.15, 'r = %.2f' % corr, transform=ax6.transAxes,fontweight='bold')
ax6.text(0.6,0.05, 'p = %.2f' % p, transform=ax6.transAxes,fontweight='bold')'''

ax1.set_ylim(-4.9,-1.2)
ax2.set_ylim(-4.9,-1.2)
ax3.set_ylim(-4.9,-1.2)
ax1.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.1f'))
ax2.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.1f'))
ax3.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.1f'))
ax1.set_xscale('log')
ax2.set_xscale('log')
ax3.set_xscale('log')
ax4.set_xscale('log')
ax5.set_xscale('log')
ax6.set_xscale('log')


ax1.xaxis.set_minor_locator(plt.NullLocator())
'''ax1.set_xticks([10**(2.8),10**(3.0),10**(3.2),10**(3.4)])
ax1.tick_params(axis='x',labelbottom=False)'''
#ax1.set_xticklabels(['$10^{2.8}$','$10^{3.0}$','$10^{3.2}$','$10^{3.4}$'])
ax2.xaxis.set_minor_locator(plt.NullLocator())
ax3.xaxis.set_minor_locator(plt.NullLocator())
ax4.xaxis.set_minor_locator(plt.NullLocator())
ax5.xaxis.set_minor_locator(plt.NullLocator())
ax6.xaxis.set_minor_locator(plt.NullLocator())

'''ax4.set_xticks([10**(2.8),10**(3.0),10**(3.2),10**(3.4)])
ax4.set_xticklabels(['$10^{2.8}$','$10^{3.0}$','$10^{3.2}$','$10^{3.4}$'])'''
ax4.set_xlabel('Flux')

ax1.set_ylabel('Proton index')
ax4.set_ylabel('Electron index')
ax5.set_xlabel('Flux')
ax6.set_xlabel('Flux')
ax2.tick_params(axis='x',labelbottom=False)
ax3.tick_params(axis='x',labelbottom=False)
ax1.grid(True,alpha=0.5)
ax2.grid(True,alpha=0.5)
ax3.grid(True,alpha=0.5)
ax4.grid(True,alpha=0.5)
ax5.grid(True,alpha=0.5)
ax6.grid(True,alpha=0.5)
plt.tight_layout()


fig2=plt.figure(figsize=(8,5),dpi=200)
ax7=fig2.add_subplot(231)
ax8=fig2.add_subplot(232)
ax9=fig2.add_subplot(233)
ax10=fig2.add_subplot(234)
ax11=fig2.add_subplot(235)
ax12=fig2.add_subplot(236)
ax7.scatter(data2['Flux'][mask_slow_m], p2[mask_slow_m],c=smap(0.1),s=70,linewidths=1.5,marker='x')
ax8.scatter(data2['Flux'][mask_medium_m], p2[mask_medium_m],c=smap(0.1),s=100,linewidths=1.5,marker='x',)
ax9.scatter(data2['Flux'][mask_fast_m], p2[mask_fast_m],s=100,linewidths=1.5,marker='x',c=smap(0.1))
ax10.scatter(data2['Flux'][mask_slow_m], e2[mask_slow_m],facecolor='none',c=smap(8),s=70,linewidths=1.5,marker='x')
ax11.scatter(data2['Flux'][mask_medium_m], e2[mask_medium_m],s=100,linewidths=1.5,marker='x',color=smap(8))
ax12.scatter(data2['Flux'][mask_fast_m], e2[mask_fast_m],s=100,linewidths=1.5,marker='x',color=smap(8))

ax7.scatter(data3['Flux'][mask_slow_o], p3[mask_slow_o],c=smap(0.1),s=70,linewidths=1.5,marker='+')
ax8.scatter(data3['Flux'][mask_medium_o], p3[mask_medium_o],s=100,linewidths=1.5,marker='+',c=smap(0.1))
ax9.scatter(data3['Flux'][mask_fast_o], p3[mask_fast_o],s=100,linewidths=1.5,marker='+',c=smap(0.1))
ax10.scatter(data3['Flux'][mask_slow_o], e3[mask_slow_o],c=smap(8),s=70,linewidths=1.5,marker='+')
ax11.scatter(data3['Flux'][mask_medium_o], e3[mask_medium_o],s=100,linewidths=1.5,marker='+',c=smap(8))
ax12.scatter(data3['Flux'][mask_fast_o], e3[mask_fast_o],s=100,linewidths=1.5,marker='+',c=smap(8))

ax7.set_ylim(-4.9,-1.2)
ax8.set_ylim(-4.9,-1.2)
ax9.set_ylim(-4.9,-1.2)
ax7.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.1f'))
ax8.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.1f'))
ax9.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.1f'))
ax7.set_xscale('log')
ax8.set_xscale('log')
ax9.set_xscale('log')
ax10.set_xscale('log')
ax11.set_xscale('log')
ax12.set_xscale('log')


ax7.xaxis.set_minor_locator(plt.NullLocator())
'''ax1.set_xticks([10**(2.8),10**(3.0),10**(3.2),10**(3.4)])
ax1.tick_params(axis='x',labelbottom=False)'''
#ax1.set_xticklabels(['$10^{2.8}$','$10^{3.0}$','$10^{3.2}$','$10^{3.4}$'])
ax8.xaxis.set_minor_locator(plt.NullLocator())
ax9.xaxis.set_minor_locator(plt.NullLocator())
ax10.xaxis.set_minor_locator(plt.NullLocator())
ax11.xaxis.set_minor_locator(plt.NullLocator())
ax12.xaxis.set_minor_locator(plt.NullLocator())

'''ax4.set_xticks([10**(2.8),10**(3.0),10**(3.2),10**(3.4)])
ax4.set_xticklabels(['$10^{2.8}$','$10^{3.0}$','$10^{3.2}$','$10^{3.4}$'])'''
ax10.set_xlabel('Flux')

ax7.set_ylabel('Proton index')
ax10.set_ylabel('Electron index')
ax11.set_xlabel('Flux')
ax12.set_xlabel('Flux')
ax8.tick_params(axis='x',labelbottom=False)
ax9.tick_params(axis='x',labelbottom=False)
ax7.grid(True,alpha=0.5)
ax8.grid(True,alpha=0.5)
ax9.grid(True,alpha=0.5)
ax10.grid(True,alpha=0.5)
ax11.grid(True,alpha=0.5)
ax12.grid(True,alpha=0.5)
plt.tight_layout()
plt.show()