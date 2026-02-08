import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import matplotlib as mpl
import numpy as np
from matplotlib import ticker
from scipy.stats import pearsonr
cmap = mpl.colormaps["tab10"].resampled(10)
smap = mpl.colormaps["RdBu"].resampled(10)
file_path = '/Users/duan/Desktop/数据/Single.xlsx'
data = pd.read_excel(file_path, sheet_name='Sheet1')
p1 = data['Spectral']
CME_s=data['CME']
fsxr_s=data['Flux']
# 2. 读 Multiple 数据 ---------------------------------------------------------
file_path2 = '/Users/duan/Desktop/数据/Multiple.xlsx'
data2 = pd.read_excel(file_path2, sheet_name='Sheet1')
CME_m=data2['CME']
fsxr_m=data2['Flux']
p2 = data2['Spectral']

file_path3 = '/Users/duan/Desktop/数据/Outside.xlsx'
data3 = pd.read_excel(file_path3, sheet_name='Sheet1')
CME_o=data3['CME']
fsxr_o=data3['Flux']
p3 = data3['Spectral']
fig=plt.figure(figsize=(12,5),dpi=200)
num_bins=6
bin_width = (np.log10(2500) - np.log10(500)) / num_bins
bins0 = np.arange(np.log10(500), np.log10(2500) + bin_width, bin_width)
hist, bin_edges = np.histogram(np.log10(data['CME']), bins=bins0)
ax1=plt.subplot(231)
ax1.bar(bin_edges[:-1],hist, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(7),linewidth=1.5)
ax1.plot(np.linspace(0,1e4,100)*0+np.log10(data['CME']).mean(), np.linspace(0,1e4,100) , linestyle='--', alpha=1,
                         linewidth=2, color=cmap(7),label='Mean')

hist, bin_edges = np.histogram(np.log10(data2['CME']), bins=bins0)
ax2=plt.subplot(232)
ax2.bar(bin_edges[:-1],hist, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(6),linewidth=1.5)
ax2.plot(np.linspace(0,1e4,100)*0+np.log10(data2['CME']).mean(), np.linspace(0,1e4,100) , linestyle='--', alpha=1,
                         linewidth=2, color=cmap(6),label='Mean')
hist, bin_edges = np.histogram(np.log10(data3['CME']), bins=bins0)
ax3=plt.subplot(233)
ax3.plot(np.linspace(0,1e4,100)*0+np.log10(data3['CME']).mean(), np.linspace(0,1e4,100) , linestyle='--', alpha=1,
                         linewidth=2, color=cmap(9),label='Mean')
ax3.bar(bin_edges[:-1],hist, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(9),linewidth=1.5)



bin_width = (np.log10(1e-3) - np.log10(1e-6)) / num_bins
bins0 = np.arange(np.log10(1e-6), np.log10(1e-3) + bin_width, bin_width)
hist, bin_edges = np.histogram(np.log10(data['Flux']), bins=bins0)
ax4=plt.subplot(234)
ax4.bar(bin_edges[:-1],hist, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(7),linewidth=1.5)
ax4.plot(np.linspace(0,1e4,100)*0+np.log10(data['Flux']).mean(), np.linspace(0,1e4,100) , linestyle='--', alpha=1,
                         linewidth=2, color=cmap(7),label='Mean')
hist, bin_edges = np.histogram(np.log10(data2['Flux']), bins=bins0)
ax5=plt.subplot(235)
ax5.bar(bin_edges[:-1],hist, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(6),linewidth=1.5)
ax5.plot(np.linspace(0,1e4,100)*0+np.log10(data2['Flux']).mean(), np.linspace(0,1e4,100) , linestyle='--', alpha=1,
                         linewidth=2, color=cmap(6),label='Mean')
hist, bin_edges = np.histogram(np.log10(data3['Flux']), bins=bins0)
ax6=plt.subplot(236)
ax6.plot(np.linspace(0,1e4,100)*0+np.log10(data3['Flux']).mean(), np.linspace(0,1e4,100) , linestyle='--', alpha=1,
                      linewidth=2, color=cmap(9),label='Mean')
ax6.bar(bin_edges[:-1],hist, width=bin_width, align='edge',alpha=1, facecolor='none', edgecolor=cmap(9),linewidth=1.5)


v_mean = 10**np.log10(data['CME']).mean()
text_str = f'$\\mathbf{{V}}_{{\\mathbf{{mean}}}} = \\mathbf{{{v_mean:.0f}}}$'
ax1.text(0.02, 0.8, text_str,
         transform=ax1.transAxes,
         color=cmap(7),
         alpha=0.9,
         fontsize=9,
         fontweight='bold')
v_mean = 10**np.log10(data2['CME']).mean()
text_str = f'$\\mathbf{{V}}_{{\\mathbf{{mean}}}} = \\mathbf{{{v_mean:.0f}}}$'
ax2.text(0.02, 0.8, text_str,
         transform=ax2.transAxes,
         color=cmap(6),
         alpha=0.9,
         fontsize=9,
         fontweight='bold')
v_mean = 10**np.log10(data3['CME']).mean()
text_str = f'$\\mathbf{{V}}_{{\\mathbf{{mean}}}} = \\mathbf{{{v_mean:.0f}}}$'
ax3.text(0.02, 0.8, text_str,
         transform=ax3.transAxes,
         color=cmap(9),
         alpha=0.9,
         fontsize=9,
         fontweight='bold')


v_mean = 10 ** np.log10(data['Flux']).mean()

# 拆成 系数 和 指数
coeff, exp = f"{v_mean:.1e}".split('e')
exp = int(exp)               # 去掉前导 0

# LaTeX 形式
text_str = rf'$\mathbf{{SXR}}_{{\mathbf{{mean}}}} = \mathbf{{{coeff}}}\times \mathbf{{10}}^{{\mathbf{{{exp}}}}}$'

# 放到图上
ax6.text(0.02, 0.8, text_str,
         transform=ax4.transAxes,
         color=cmap(7),
         alpha=0.9,
         fontsize=9,
         fontweight='bold')
v_mean = 10 ** np.log10(data2['Flux']).mean()

# 拆成 系数 和 指数
coeff, exp = f"{v_mean:.1e}".split('e')
exp = int(exp)               # 去掉前导 0

# LaTeX 形式
text_str = rf'$\mathbf{{SXR}}_{{\mathbf{{mean}}}} = \mathbf{{{coeff}}}\times \mathbf{{10}}^{{\mathbf{{{exp}}}}}$'

# 放到图上
ax6.text(0.02, 0.8, text_str,
         transform=ax5.transAxes,
         color=cmap(6),
         alpha=0.9,
         fontsize=9,
         fontweight='bold')
v_mean = 10 ** np.log10(data3['Flux']).mean()

# 拆成 系数 和 指数
coeff, exp = f"{v_mean:.1e}".split('e')
exp = int(exp)               # 去掉前导 0

# LaTeX 形式
text_str = rf'$\mathbf{{SXR}}_{{\mathbf{{mean}}}} = \mathbf{{{coeff}}}\times \mathbf{{10}}^{{\mathbf{{{exp}}}}}$'

# 放到图上
ax6.text(0.02, 0.8, text_str,
         transform=ax6.transAxes,
         color=cmap(9),
         alpha=0.9,
         fontsize=9,
         fontweight='bold')
ax1.set_ylim(0,10)
ax2.set_ylim(0,10)
ax3.set_ylim(0,10)
ax4.set_ylim(0,10)
ax5.set_ylim(0,10)
ax6.set_ylim(0,10)
ax1.grid(True,alpha=0.5,axis='y')
ax2.grid(True,alpha=0.5,axis='y')
ax3.grid(True,alpha=0.5,axis='y')
ax4.grid(True,alpha=0.5,axis='y')
ax5.grid(True,alpha=0.5,axis='y')
ax6.grid(True,alpha=0.5,axis='y')
ax1.set_xticks([2.8,3.0,3.2,3.4])
ax1.set_xticklabels(['$10^{2.8}$','$10^{3.0}$','$10^{3.2}$','$10^{3.4}$'])
ax2.set_xticks([2.8,3.0,3.2,3.4])
ax2.set_xticklabels(['$10^{2.8}$','$10^{3.0}$','$10^{3.2}$','$10^{3.4}$'])
ax3.set_xticks([2.8,3.0,3.2,3.4])
ax3.set_xticklabels(['$10^{2.8}$','$10^{3.0}$','$10^{3.2}$','$10^{3.4}$'])
ax4.set_xticks([-6,-5,-4,-3])
ax4.set_xticklabels(['$10^{-6.0}$','$10^{-5.0}$','$10^{-4.0}$','$10^{-3.0}$'])
ax5.set_xticks([-6,-5,-4,-3])
ax5.set_xticklabels(['$10^{-6.0}$','$10^{-5.0}$','$10^{-4.0}$','$10^{-3.0}$'])
ax6.set_xticks([-6,-5,-4,-3])
ax6.set_xticklabels(['$10^{-6.0}$','$10^{-5.0}$','$10^{-4.0}$','$10^{-3.0}$'])
ax1.set_ylabel('Numbers')
ax4.set_ylabel('Numbers')
ax1.set_xlabel('CME speed [km/s]')
ax2.set_xlabel('CME speed [km/s]')
ax3.set_xlabel('CME speed [km/s]')
ax4.set_xlabel('F [km/s]')
ax5.set_xlabel('CME speed [km/s]')
ax6.set_xlabel('CME speed [km/s]')
plt.tight_layout()
plt.show()