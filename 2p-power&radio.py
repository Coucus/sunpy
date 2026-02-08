import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import matplotlib as mpl
import numpy as np
from matplotlib import ticker
from scipy.stats import pearsonr
cmap = mpl.colormaps["viridis"].resampled(10)
smap = mpl.colormaps["spring"].resampled(10)
file_path = '/Users/duan/Desktop/数据/Single.xlsx'
data = pd.read_excel(file_path, sheet_name='Sheet1')
dur_s=data['Dur']
p1 = -data['Spectral']
CME_s=data['CME']
fsxr_s=data['Flux']
EF_s=data['II-e']
SF_s=data['II-s']
# 2. 读 Multiple 数据 ---------------------------------------------------------
file_path2 = '/Users/duan/Desktop/数据/Multiple.xlsx'
data2 = pd.read_excel(file_path2, sheet_name='Sheet1')
dur_m=data2['Dur']
CME_m=data2['CME']
fsxr_m=data2['Flux']
p2 = -data2['Spectral']
EF_m=data2['II-e']
SF_m=data2['II-s']
file_path3 = '/Users/duan/Desktop/数据/Outside.xlsx'
data3 = pd.read_excel(file_path3, sheet_name='Sheet1')
dur_o=data3['Dur']
CME_o=data3['CME']
fsxr_o=data3['Flux']
p3 = -data3['Spectral']
EF_o=data3['II-e']
SF_o=data3['II-s']
file_path = '/Users/duan/Desktop/数据/Single.xlsx'
data = pd.read_excel(file_path, sheet_name='Sheet2')
e1 = -data['Spectral']

# 2. 读 Multiple 数据 ---------------------------------------------------------
file_path2 = '/Users/duan/Desktop/数据/Multiple.xlsx'
data2 = pd.read_excel(file_path2, sheet_name='Sheet2')

e2 = -data2['Spectral']

file_path3 = '/Users/duan/Desktop/数据/Outside.xlsx'
data3 = pd.read_excel(file_path3, sheet_name='Sheet2')

e3 = -data3['Spectral']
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
all_flux = pd.concat([dur_s, dur_m, dur_o])
ax1.scatter(SF_s, p1,facecolor='none',ec=cmap(0.1),s=100,linewidths=1.5)
ax1.scatter(SF_m, p2,facecolor='none',ec=cmap(0.1),s=100,linewidths=1.5,marker='o')
ax1.scatter(SF_o, p3,facecolor='none',ec=cmap(0.1),s=100,linewidths=1.5,marker='o')
corr, p = pearsonr(all_p, all_II_s)
coefficients = np.polyfit(np.log10(all_II_s),  all_p,1)
polynomial = np.poly1d(coefficients)
x_fit = np.linspace(0.8, 2.5, 100)
y_fit = polynomial(x_fit)
ax1.plot(10**x_fit, y_fit, c=smap(1),linewidth=2,alpha=0.65)
ax1.text(0.05,0.9, 'r = %.2f' % corr, transform=ax1.transAxes,fontweight='bold')
ax1.text(0.05,0.8, 'p = %.2f' % p, transform=ax1.transAxes,fontweight='bold')
ax2.scatter(EF_s, p1,facecolor='none',ec=cmap(0.1),s=100,linewidths=1.5)
ax2.scatter(EF_m, p2,facecolor='none',ec=cmap(0.1),s=100,linewidths=1.5,marker='o')
ax2.scatter(EF_o, p3,facecolor='none',ec=cmap(0.1),s=100,linewidths=1.5,marker='o')
corr, p = pearsonr(all_p, all_II_e)
ax2.text(0.6,0.9, 'r = %.2f' % corr, transform=ax2.transAxes,fontweight='bold')
ax2.text(0.6,0.8, 'p = %.2f' % p, transform=ax2.transAxes,fontweight='bold')
ax3.scatter(dur_s, p1,facecolor='none',ec=cmap(0.1),s=100,linewidths=1.5)
ax3.scatter(dur_m, p2,facecolor='none',ec=cmap(0.1),s=100,linewidths=1.5,marker='o')
ax3.scatter(dur_o, p3,facecolor='none',ec=cmap(0.1),s=100,linewidths=1.5,marker='o')
corr, p = pearsonr(all_p, all_flux)
ax3.text(0.05,0.9, 'r = %.2f' % corr, transform=ax3.transAxes,fontweight='bold')
ax3.text(0.05,0.8, 'p = %.2f' % p, transform=ax3.transAxes,fontweight='bold')
ax4.scatter(SF_s, e1,c=cmap(0.1),s=100,linewidths=1.5,marker='x')
ax4.scatter(SF_m, e2,c=cmap(0.1),s=100,linewidths=1.5,marker='x')
ax4.scatter(SF_o, e3,c=cmap(0.1),s=100,linewidths=1.5,marker='x')
corr, p = pearsonr(all_e, all_II_s)
ax4.text(0.05,0.9, 'r = %.2f' % corr, transform=ax4.transAxes,fontweight='bold')
ax4.text(0.05,0.8, 'p = %.2f' % p, transform=ax4.transAxes,fontweight='bold')
ax5.scatter(EF_s, e1,c=cmap(0.1),s=100,linewidths=1.5,marker='x')
ax5.scatter(EF_m, e2,c=cmap(0.1),s=100,linewidths=1.5,marker='x')
ax5.scatter(EF_o, e3,c=cmap(0.1),s=100,linewidths=1.5,marker='x')
corr, p = pearsonr(all_e, all_II_e)
ax5.text(0.6,0.9, 'r = %.2f' % corr, transform=ax5.transAxes,fontweight='bold')
ax5.text(0.6,0.8, 'p = %.2f' % p, transform=ax5.transAxes,fontweight='bold')
ax6.scatter(dur_s, e1,marker='x',c=cmap(0.1),s=100,linewidths=1.5)
ax6.scatter(dur_m, e2,marker='x',c=cmap(0.1),s=100,linewidths=1.5,)
ax6.scatter(dur_o, e3,marker='x',c=cmap(0.1),s=100,linewidths=1.5)
corr, p = pearsonr(all_e, all_flux)
ax6.text(0.05,0.9, 'r = %.2f' % corr, transform=ax6.transAxes,fontweight='bold')
ax6.text(0.05,0.8, 'p = %.2f' % p, transform=ax6.transAxes,fontweight='bold')

ax1.set_ylim(1.7,5.5)
ax2.set_ylim(1.7,5.5)
ax3.set_ylim(1.7,5.5)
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
ax4.set_xlabel('Starting Frequency [MHz]')
ax1.set_ylabel('Proton index')
ax4.set_ylabel('Electron index')
ax5.set_xlabel('Ending Frequency [MHz]')
ax6.set_xlabel('Duration [Min]')
ax2.tick_params(axis='x',labelbottom=False)
ax3.tick_params(axis='x',labelbottom=False)
ax1.tick_params(axis='x',labelbottom=False)
ax1.grid(True,alpha=0.5)
ax2.grid(True,alpha=0.5)
ax3.grid(True,alpha=0.5)
ax4.grid(True,alpha=0.5)
ax5.grid(True,alpha=0.5)
ax6.grid(True,alpha=0.5)

ax1.text(0.01,1.02,'(a1)',transform=ax1.transAxes,
        color='k',fontsize=12,alpha=1)
ax2.text(0.01,1.02,'(a2)',transform=ax2.transAxes,
        color='k',fontsize=12,alpha=1)
ax3.text(0.01,1.02,'(a3)',transform=ax3.transAxes,
     color='k',fontsize=12,alpha=1)
ax4.text(0.01,1.02,'(b1)',transform=ax4.transAxes,
        color='k',fontsize=12,alpha=1)
ax5.text(0.01,1.02,'(b2)',transform=ax5.transAxes,
        color='k',fontsize=12,alpha=1)
ax6.text(0.01,1.02,'(b3)',transform=ax6.transAxes,
        color='k',fontsize=12,alpha=1)
plt.tight_layout()
plt.show()


