import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import pearsonr
import matplotlib as mpl

cmap = mpl.cm.get_cmap("viridis", 10)
smap = mpl.cm.get_cmap("spring",10)
amap=mpl.cm.get_cmap("plasma",15)
tmap=mpl.cm.get_cmap("terrain",10)
# 读取Excel文件

df1 = pd.read_excel('/Users/duan/Desktop/sep/Finalfig/SolarErupDB_Kazachenko2023_V3_back.xlsx')

# 定义速度的范围和标签
bins = [0,359,float('inf')]
labels = [1,2]

# 使用 pd.cut() 进行分类
width = df1['width(deg)']





Unsigned = df1['Unsigned AR flux [Mx]']
flux = df1['Flare peak X-ray flux[W/m^2]']
cmespeed = df1['Vcme(km/s)']
E_total = df1['E_TOTAL[erg cm^-1] ']
sep = df1['SEP']
area_hed = df1['AREA_HED[CM^2]']
area_hed = pd.to_numeric(area_hed, errors='coerce')
flux_hed = df1['Flux_HED [Mx]']
flux_hed = pd.to_numeric(flux_hed, errors='coerce')
shear = df1['SHEAR[DEG]']
uj_mean = df1['UJ_MEAN[mA m^-2]']
j_t = df1['J_TOTAL[A]']
uhc_mean = df1['UHC_MEAN[G^2 m^-1]']
hc_total = df1['HC_TOTAL[G^2 m^-1]']
gbh_mean = df1['GBH_MEAN[G m^-1]']
alp = df1['ALP_MEAN [Mm^-1]']
nl=df1['LPIL [Mm]']
lon=df1['Lon [deg]']
lat=df1['Lat [deg]']
AR= df1['AR-type']
mask_pho =  ~np.isnan(E_total)
mask_cme =  ~np.isnan(cmespeed)
mask_2016= df1['GOES Peak X-ray flux [W/m^2]']!=0
mask_sep = sep !=1
mask_sep1 = sep == 1

widthtype = pd.cut(width[mask_cme], bins=bins, labels=labels, right=False)
ratio = abs(alp[mask_pho &mask_cme])/Unsigned[mask_pho & mask_cme]
ratio1 = cmespeed[mask_pho &mask_cme]/abs(alp[mask_pho &mask_cme])

fig11= plt.figure(figsize=(18,12))
plt.subplots_adjust(hspace=0.3)
ax1= fig11.add_subplot(2,3,1)
ax2= fig11.add_subplot(2,3,2)
ax3= fig11.add_subplot(2,3,3)
ax4= fig11.add_subplot(2,3,4)
ax5= fig11.add_subplot(2,3,5)
ax6= fig11.add_subplot(2,3,6)

fig12= plt.figure(figsize=(18,12))
xx1= fig12.add_subplot(2,3,1)
xx2= fig12.add_subplot(2,3,2)
xx3= fig12.add_subplot(2,3,3)
xx4= fig12.add_subplot(2,3,4)
xx5= fig12.add_subplot(2,3,5)
xx6= fig12.add_subplot(2,3,6)
num_bins = 7
for type in widthtype.unique():
    mask = widthtype == type
    if type ==2:
      for i in AR.unique():
            if i == 1:
                maskAR = AR != 0
                bin_width = (np.log10(E_total.max()) - np.log10(E_total.min())) / num_bins
                bins0 = np.arange(np.log10(E_total.min()), np.log10(E_total.max()) + bin_width, bin_width)
                hist, bin_edges = np.histogram(np.log10(E_total[mask_pho & mask_cme & mask & mask_sep&maskAR]), bins=bins0)
                hist1, bin_edges1 = np.histogram(np.log10(E_total[mask_pho & mask_cme & mask & mask_sep1&maskAR]), bins=bins0)
                print(len(E_total[mask_pho & mask_cme & mask & mask_sep&maskAR]),len(E_total[mask_pho & mask_cme & mask & mask_sep1&maskAR]))
                error = 100 * np.sqrt(hist / (hist + hist1) * (1 - hist / (hist + hist1)) / (hist + hist1))
                error1 = 100 * np.sqrt(hist1 / (hist + hist1) * (1 - hist1 / (hist + hist1)) / (hist + hist1))
                ax1.bar(bin_edges[:-1], 100 * hist /(hist+hist1), width=bin_width, yerr=error,  align='edge', color=cmap(5), alpha=0.3,
                        label='Halo (No SEP)', facecolor='none', edgecolor=cmap(5), hatch='//',ecolor=cmap(5),capsize=3)

                ax1.bar(bin_edges1[:-1], -100 * hist1 /(hist+hist1), width=bin_width, yerr=error1,align='edge',color=cmap(1),alpha=1,
                        label='Halo (SEP)', facecolor='none', edgecolor=cmap(1),ecolor=cmap(1),capsize=3)
                ax1.plot(np.linspace(0, 1e4, 100) * 0 + np.log10(
                    E_total[mask_pho & mask_cme & mask & mask_sep & maskAR]).mean(), np.linspace(0, 1e4, 100),
                         linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5), label='Mean')
                ax1.plot(np.linspace(0, -1e4, 100) * 0 + np.log10(
                    E_total[mask_pho & mask_cme & mask & mask_sep1 & maskAR]).mean(), np.linspace(0, -1e4, 100),
                         linestyle='--', alpha=1,
                         linewidth=3, color=cmap(1),
                         label='Mean')
                bin_width = (np.log10(j_t.max()) - np.log10(j_t.min())) / num_bins
                bins0 = np.arange(np.log10(j_t.min()), np.log10(j_t.max()) + bin_width, bin_width)
                hist, bin_edges = np.histogram(np.log10(j_t[mask_pho & mask_cme & mask & mask_sep & maskAR]),
                                               bins=bins0)
                hist1, bin_edges1 = np.histogram(np.log10(j_t[mask_pho & mask_cme & mask & mask_sep1 & maskAR]),
                                                 bins=bins0)
                error = 100 * np.sqrt(hist / (hist + hist1) * (1 - hist / (hist + hist1)) / (hist + hist1))
                error1 = 100 * np.sqrt(hist1 / (hist + hist1) * (1 - hist1 / (hist + hist1)) / (hist + hist1))
                ax2.bar(bin_edges[:-1], 100 * hist / (hist+hist1),
                        width=bin_width, yerr=error,align='edge', color=cmap(5), alpha=0.3, facecolor='none', edgecolor=cmap(5), hatch='//',ecolor=cmap(5),capsize=3)
                ax2.bar(bin_edges1[:-1], -100 * hist1 / (hist+hist1),
                        width=bin_width, yerr=error,align='edge', color=cmap(1), alpha=1, facecolor='none', edgecolor=cmap(1),ecolor=cmap(1),capsize=3)
                ax2.plot(np.linspace(0, 1e4, 100) * 0 + np.log10(
                    j_t[mask_pho & mask_cme & mask & mask_sep & maskAR]).mean(), np.linspace(0, 1e4, 100),
                         linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5),
                         label='Mean={:.1g}'.format(E_total[mask_pho & mask_cme & mask & mask_sep & maskAR].mean()))
                ax2.plot(np.linspace(0, -1e4, 100) * 0 + np.log10(
                    j_t[mask_pho & mask_cme & mask & mask_sep1 & maskAR]).mean(), np.linspace(0, -1e4, 100),
                         linestyle='--', alpha=1,
                         linewidth=3, color=cmap(1),
                         label='Mean={:.1g}'.format(E_total[mask_pho & mask_cme & mask & mask_sep1 & maskAR].mean()))
                bin_width = (np.log10(flux_hed.max()) - np.log10(flux_hed.min())) / num_bins
                bins0 = np.arange(np.log10(flux_hed.min()), np.log10(flux_hed.max()) + bin_width, bin_width)
                hist, bin_edges = np.histogram(np.log10(flux_hed[mask_pho & mask_cme & mask & mask_sep & maskAR]),
                                               bins=bins0)
                hist1, bin_edges1 = np.histogram(np.log10(flux_hed[mask_pho & mask_cme & mask & mask_sep1 & maskAR]),
                                                 bins=bins0)
                error = 100 * np.sqrt(hist / (hist + hist1) * (1 - hist / (hist + hist1)) / (hist + hist1))
                error1 = 100 * np.sqrt(hist1 / (hist + hist1) * (1 - hist1 / (hist + hist1)) / (hist + hist1))
                ax3.bar(bin_edges[:-1], 100 * hist / (hist + hist1),
                        width=bin_width, yerr=error, align='edge', color=cmap(5), alpha=0.3, facecolor='none',
                        edgecolor=cmap(5), hatch='//', ecolor=cmap(5), capsize=3)
                ax3.bar(bin_edges1[:-1], -100 * hist1 / (hist + hist1),
                        width=bin_width, yerr=error, align='edge', color=cmap(1), alpha=1, facecolor='none',
                        edgecolor=cmap(1), ecolor=cmap(1), capsize=3)
                ax3.plot(np.linspace(0, 1e4, 100) * 0 + np.log10(
                    flux_hed[mask_pho & mask_cme & mask & mask_sep & maskAR]).mean(), np.linspace(0, 1e4, 100),
                         linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5),
                         label='Mean={:.1g}'.format(flux_hed[mask_pho & mask_cme & mask & mask_sep & maskAR].mean()))
                ax3.plot(np.linspace(0, -1e4, 100) * 0 + np.log10(
                    flux_hed[mask_pho & mask_cme & mask & mask_sep1 & maskAR]).mean(), np.linspace(0, -1e4, 100),
                         linestyle='--', alpha=1,
                         linewidth=3, color=cmap(1),
                         label='Mean={:.1g}'.format(flux_hed[mask_pho & mask_cme & mask & mask_sep1 & maskAR].mean()))
                bin_width = (np.log10(abs(alp)).max() - np.log10(abs(alp)).min()) / num_bins
                bins0 = np.arange(np.log10(abs(alp)).min(), np.log10(abs(alp)).max() + bin_width, bin_width)
                hist, bin_edges = np.histogram(np.log10(abs(alp[mask_pho & mask_cme & mask & mask_sep & maskAR])),
                                               bins=bins0)
                hist1, bin_edges1 = np.histogram(np.log10(abs(alp[mask_pho & mask_cme & mask & mask_sep1 & maskAR])),
                                                 bins=bins0)
                error = 100 * np.sqrt(hist / (hist + hist1) * (1 - hist / (hist + hist1)) / (hist + hist1))
                error1 = 100 * np.sqrt(hist1 / (hist + hist1) * (1 - hist1 / (hist + hist1)) / (hist + hist1))
                ax4.bar(bin_edges[:-1], 100 * hist / (hist + hist1),
                        width=bin_width, yerr=error, align='edge', color=cmap(5), alpha=0.3, facecolor='none',
                        edgecolor=cmap(5), hatch='//', ecolor=cmap(5), capsize=3)
                ax4.bar(bin_edges1[:-1], -100 * hist1 / (hist + hist1),
                        width=bin_width, yerr=error, align='edge', color=cmap(1), alpha=1, facecolor='none',
                        edgecolor=cmap(1), ecolor=cmap(1), capsize=3)
                ax4.plot(np.linspace(0, 1e4, 100) * 0 + np.log10(
                    abs(alp[mask_pho & mask_cme & mask & mask_sep & maskAR])).mean(), np.linspace(0, 1e4, 100),
                         linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5),
                         label='Mean={:.1g}'.format(abs(alp[mask_pho & mask_cme & mask & mask_sep & maskAR].mean())))
                ax4.plot(np.linspace(0, -1e4, 100) * 0 + np.log10(
                    abs(alp[mask_pho & mask_cme & mask & mask_sep1 & maskAR])).mean(), np.linspace(0, -1e4, 100),
                         linestyle='--', alpha=1,
                         linewidth=3, color=cmap(1),
                         label='Mean={:.1g}'.format(abs(alp[mask_pho & mask_cme & mask & mask_sep1 & maskAR].mean())))
                bin_width = (np.log10(Unsigned.max()) - np.log10(Unsigned.min())) / num_bins
                bins0 = np.arange(np.log10(Unsigned.min()), np.log10(Unsigned.max()) + bin_width, bin_width)
                hist, bin_edges = np.histogram(np.log10(Unsigned[mask_pho & mask_cme & mask & mask_sep & maskAR]),
                                               bins=bins0)
                hist1, bin_edges1 = np.histogram(np.log10(Unsigned[mask_pho & mask_cme & mask & mask_sep1 & maskAR]),
                                                 bins=bins0)
                error = 100 * np.sqrt(hist / (hist + hist1) * (1 - hist / (hist + hist1)) / (hist + hist1))
                error1 = 100 * np.sqrt(hist1 / (hist + hist1) * (1 - hist1 / (hist + hist1)) / (hist + hist1))
                ax5.bar(bin_edges[:-1], 100 * hist / (hist + hist1),
                        width=bin_width, yerr=error, align='edge', color=cmap(5), alpha=0.3, facecolor='none',
                        edgecolor=cmap(5), hatch='//', ecolor=cmap(5), capsize=3)
                ax5.bar(bin_edges1[:-1], -100 * hist1 / (hist + hist1),
                        width=bin_width, yerr=error, align='edge', color=cmap(1), alpha=1, facecolor='none',
                        edgecolor=cmap(1), ecolor=cmap(1), capsize=3)
                ax5.plot(np.linspace(0, 1e4, 100) * 0 + np.log10(
                    Unsigned[mask_pho & mask_cme & mask & mask_sep & maskAR]).mean(), np.linspace(0, 1e4, 100),
                         linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5),
                         label='Mean={:.1g}'.format(E_total[mask_pho & mask_cme & mask & mask_sep & maskAR].mean()))
                ax5.plot(np.linspace(0, -1e4, 100) * 0 + np.log10(
                    Unsigned[mask_pho & mask_cme & mask & mask_sep1 & maskAR]).mean(), np.linspace(0, -1e4, 100),
                         linestyle='--', alpha=1,
                         linewidth=3, color=cmap(1),
                         label='Mean={:.1g}'.format(E_total[mask_pho & mask_cme & mask & mask_sep1 & maskAR].mean()))
                bin_width = (shear.max() - shear.min()) / num_bins
                bins0 = np.arange(shear.min(), shear.max() + bin_width, bin_width)
                hist, bin_edges = np.histogram(shear[mask_pho & mask_cme & mask & mask_sep & maskAR],
                                               bins=bins0)
                hist1, bin_edges1 = np.histogram(shear[mask_pho & mask_cme & mask & mask_sep1 & maskAR],
                                                 bins=bins0)
                error = 100 * np.sqrt(hist / (hist + hist1) * (1 - hist / (hist + hist1)) / (hist + hist1))
                error1 = 100 * np.sqrt(hist1 / (hist + hist1) * (1 - hist1 / (hist + hist1)) / (hist + hist1))
                ax6.bar(bin_edges[:-1], 100 * hist / (hist + hist1),
                        width=bin_width, yerr=error, align='edge', color=cmap(5), alpha=0.3, facecolor='none',
                        edgecolor=cmap(5), hatch='//', ecolor=cmap(5), capsize=3)
                ax6.bar(bin_edges1[:-1], -100 * hist1 / (hist + hist1),
                        width=bin_width, yerr=error, align='edge', color=cmap(1), alpha=1, facecolor='none',
                        edgecolor=cmap(1), ecolor=cmap(1), capsize=3)
                ax6.plot(np.linspace(0, 1e4, 100) * 0 + shear[mask_pho & mask_cme & mask & mask_sep & maskAR].mean(), np.linspace(0, 1e4, 100),
                         linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5),
                         label='Mean={:.1g}'.format(shear[mask_pho & mask_cme & mask & mask_sep & maskAR].mean()))
                ax6.plot(np.linspace(0, -1e4, 100) * 0 + shear[mask_pho & mask_cme & mask & mask_sep1 & maskAR].mean(), np.linspace(0, -1e4, 100),
                         linestyle='--', alpha=1,
                         linewidth=3, color=cmap(1),
                         label='Mean={:.1g}'.format(shear[mask_pho & mask_cme & mask & mask_sep1 & maskAR].mean()))
ax1.set_xlabel('$E_{total}$ [erg cm$^{-1}$]',fontsize=20)
ax2.set_xlabel('$J_{total}$ [A]',fontsize=20)
ax3.set_xlabel('$\Phi_{HED}$ [Mx]',fontsize=20)
ax4.set_xlabel(r'$\alpha_{mean}$ [Mm$^{-1}$]',fontsize=20)
ax5.set_xlabel('$\Phi_{AR}$ [Mx]',fontsize=20)
ax6.set_xlabel('$\Psi$ [Deg]',fontsize=20)

ax3.tick_params(axis='both', labelsize=20)
ax2.tick_params(axis='both', labelsize=20)
ax1.tick_params(axis='both', labelsize=20)
ax4.tick_params(axis='both', labelsize=20)
ax6.tick_params(axis='both', labelsize=20)
ax5.tick_params(axis='both', labelsize=20)

ax1.set_ylim(-110,110)
ax2.set_ylim(-110,110)
ax3.set_ylim(-110,110)
ax4.set_ylim(-110,110)
ax5.set_ylim(-110,110)
ax6.set_ylim(-110,110)

ax1.grid(axis='y', linestyle='-', alpha=0.5)
ax2.grid(axis='y', linestyle='-', alpha=0.5)
ax3.grid(axis='y', linestyle='-', alpha=0.5)
ax4.grid(axis='y', linestyle='-', alpha=0.5)
ax5.grid(axis='y', linestyle='-', alpha=0.5)
ax6.grid(axis='y', linestyle='-', alpha=0.5)



# 自定义刻度标签：将负值转换为绝对值
yticks = ax1.get_yticks()
custom_labels = [int(abs(label)) for label in yticks]

# 设置新的刻度标签

ax1.set_yticklabels(custom_labels)
ax2.set_yticklabels(custom_labels)
ax3.set_yticklabels(custom_labels)
ax4.set_yticklabels(custom_labels)
ax5.set_yticklabels(custom_labels)
ax6.set_yticklabels(custom_labels)

ax1.set_ylabel('Count Rate [%]',fontsize=20)
ax4.set_ylabel('Count Rate [%]',fontsize=20)

ax1.set_xticks([20,21,22,23,24])
ax1.set_xticklabels(['$10^{20}$','$10^{21}$','$10^{22}$','$10^{23}$','$10^{24}$'])
ax2.set_xticks([9,10,11,12,13])
ax2.set_xticklabels(['$10^{9}$','$10^{10}$','$10^{11}$','$10^{12}$','$10^{13}$'])
ax3.set_xticks([18,19,20,21,22])
ax3.set_xticklabels(['$10^{18}$','$10^{19}$','$10^{20}$','$10^{21}$','$10^{22}$'])
ax4.set_xticks([-3,-2,-1,0])
ax4.set_xticklabels(['$10^{-3}$','$10^{-2}$','$10^{-1}$','$10^{0}$'])
ax5.set_xticks([22.0,22.5,23.0])
ax5.set_xticklabels(['$10^{22}$','$10^{22.5}$','$10^{23}$'])
ax6.set_xticks([30,40,50,60,70])
ax6.set_xticklabels(['$30$','$40$','$50$','$60$','$70$'])
ax1.text(0.01 ,1.01, r'$(a)$',transform=ax1.transAxes,color='black',fontsize=20)
ax2.text(0.01 ,1.01, r'$(b)$',transform=ax2.transAxes,color='black',fontsize=20)
ax3.text(0.01 ,1.01, r'$(c)$',transform=ax3.transAxes,color='black',fontsize=20)
ax4.text(0.01 ,1.01, r'$(d)$',transform=ax4.transAxes,color='black',fontsize=20)
ax5.text(0.01 ,1.01, r'$(e)$',transform=ax5.transAxes,color='black',fontsize=20)
ax6.text(0.01 ,1.01, r'$(f)$',transform=ax6.transAxes,color='black',fontsize=20)

ax1.legend(fontsize=10.5)

plt.show()