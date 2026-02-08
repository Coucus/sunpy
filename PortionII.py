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
flux = df1['Flare peak X-ray flux[W/m^2]']
cmespeed = df1['Vcme(km/s)']
T = df1['Peak temperature [MK]']
EM = df1['Peak EM [1e48 cm-3]']
dur = df1['GOES duration [sec]']
Unsigned = df1['Unsigned AR flux [Mx]']
recflux = df1['Reconnection flux [Mx]']
recrate = df1['Reconnection flux rate [Mx/s]']
recrate = pd.to_numeric(recrate, errors='coerce')
ARarea = df1['AR area [cm^2]']
Rbarea = df1['Ribbon area [cm^2]']
Rbarea = pd.to_numeric(Rbarea,errors='coerce')
fluxratio = df1['Flux: ratio [%]']
arearatio = df1['Area: ratio [%]']




Unsigned = df1['Unsigned AR flux [Mx]']
AR= df1['AR-type']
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

mask_pho =  ~np.isnan(E_total)
mask_cme =  ~np.isnan(cmespeed)
mask_2016= ~np.isnan(df1['GOES start time'])
mask_sep = sep !=1
mask_sep1 = sep == 1

widthtype = pd.cut(width[mask_cme], bins=bins, labels=labels, right=False)

fig8 = plt.figure(figsize=(18,12))
plt.subplots_adjust(hspace=0.3)
ax1= fig8.add_subplot(2,3,1)
ax2= fig8.add_subplot(2,3,2)
ax3= fig8.add_subplot(2,3,3)
ax4= fig8.add_subplot(2,3,4)
ax5= fig8.add_subplot(2,3,5)
ax6= fig8.add_subplot(2,3,6)
ax1.grid(True, linestyle='-', alpha=0.3)
ax2.grid(True, linestyle='-', alpha=0.3)
ax3.grid(True, linestyle='-', alpha=0.3)
ax4.grid(True, linestyle='-', alpha=0.3)
ax5.grid(True, linestyle='-', alpha=0.3)
ax6.grid(True, linestyle='-', alpha=0.3)

num_bins = 5
for type in widthtype.unique():
    mask = widthtype == type
    if type ==2:
      for i in AR.unique():
            if i == 1:
                maskAR = AR != 0
                bin_width = (np.log10(Unsigned[mask_2016& mask&mask_cme].max()) - np.log10(Unsigned[mask_2016& mask&mask_cme].min())) / num_bins
                bins0 = np.arange(np.log10(Unsigned[mask_2016& mask&mask_cme].min()), np.log10(Unsigned[mask_2016& mask&mask_cme].max()) + bin_width, bin_width)
                hist, bin_edges = np.histogram(np.log10(Unsigned[mask_2016 & mask&mask_cme&mask_sep&mask&maskAR]), bins=bins0)
                print(hist)
                hist1, bin_edges1 = np.histogram(np.log10(Unsigned[mask&mask_sep1&mask_2016&maskAR]), bins=bins0)

                ax1.bar(bin_edges[:-1], 100 * hist /(hist+hist1), width=bin_width, align='edge', color=cmap(5), alpha=0.3,
                        label='Halo (No SEP)', facecolor='none', edgecolor=cmap(5), hatch='//')
                ax1.plot(np.linspace(0,1e4,100)*0+np.log10(Unsigned[mask_2016 & mask&mask_cme&mask_sep&mask&maskAR]).mean(), np.linspace(0,1e4,100) , linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5),label='Mean')
                ax1.plot(np.linspace(0, -1e4, 100) * 0 + np.log10(
                    Unsigned[mask&mask_sep1&mask_2016&maskAR]).mean(), np.linspace(0, -1e4, 100),
                         linestyle='--', alpha=1,
                         linewidth=3, color=cmap(1),
                         label='Mean')
                ax1.bar(bin_edges1[:-1], -100 * hist1 /(hist+hist1), width=bin_width, align='edge',color=cmap(1),alpha=1,
                        label='Halo (SEP)', facecolor='none', edgecolor=cmap(1))

                bin_width = (np.log10(ARarea[mask_2016& mask&mask_cme].max()) - np.log10(ARarea[mask_2016& mask&mask_cme].min())) / num_bins
                bins0 = np.arange(np.log10(ARarea[mask_2016& mask&mask_cme].min()), np.log10(ARarea[mask_2016& mask&mask_cme].max()) + bin_width,
                                  bin_width)
                hist, bin_edges = np.histogram(
                    np.log10(ARarea[mask_2016 & mask & mask_cme & mask_sep & mask & maskAR]), bins=bins0)
                hist1, bin_edges1 = np.histogram(np.log10(ARarea[mask & mask_sep1 & mask_2016 & maskAR]), bins=bins0)

                ax2.bar(bin_edges[:-1], 100 * hist / (hist + hist1), width=bin_width, align='edge', color=cmap(5),
                        alpha=0.3,
                        label='Halo (No SEP)', facecolor='none', edgecolor=cmap(5), hatch='//')
                ax2.plot(np.linspace(0, 1e4, 100) * 0 + np.log10(
                    ARarea[mask_2016 & mask & mask_cme & mask_sep & mask & maskAR]).mean(), np.linspace(0, 1e4, 100),
                         linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5), label='Mean')
                ax2.plot(np.linspace(0, -1e4, 100) * 0 + np.log10(
                    ARarea[mask & mask_sep1 & mask_2016 & maskAR]).mean(), np.linspace(0, -1e4, 100),
                         linestyle='--', alpha=1,
                         linewidth=3, color=cmap(1),
                         label='Mean')
                ax2.bar(bin_edges1[:-1], -100 * hist1 / (hist + hist1), width=bin_width, align='edge', color=cmap(1),
                        alpha=1,
                        label='Halo (SEP)', facecolor='none', edgecolor=cmap(1))

                bin_width = (np.log10(recflux[mask_2016& mask&mask_cme].max()) - np.log10(recflux[mask_2016& mask&mask_cme].min())) / num_bins
                bins0 = np.arange(np.log10(recflux[mask_2016& mask&mask_cme].min()), np.log10(recflux[mask_2016& mask&mask_cme].max()) + bin_width,
                                  bin_width)
                hist, bin_edges = np.histogram(
                    np.log10(recflux[mask_2016 & mask & mask_cme & mask_sep & mask & maskAR]), bins=bins0)
                hist1, bin_edges1 = np.histogram(np.log10(recflux[mask & mask_sep1 & mask_2016 & maskAR]), bins=bins0)

                ax3.bar(bin_edges[:-1], 100 * hist / (hist + hist1), width=bin_width, align='edge', color=cmap(5),
                        alpha=0.3,
                        label='Halo (No SEP)', facecolor='none', edgecolor=cmap(5), hatch='//')
                ax3.plot(np.linspace(0, 1e4, 100) * 0 + np.log10(
                    recflux[mask_2016 & mask & mask_cme & mask_sep & mask & maskAR]).mean(), np.linspace(0, 1e4, 100),
                         linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5), label='Mean')
                ax3.plot(np.linspace(0, -1e4, 100) * 0 + np.log10(
                    recflux[mask & mask_sep1 & mask_2016 & maskAR]).mean(), np.linspace(0, -1e4, 100),
                         linestyle='--', alpha=1,
                         linewidth=3, color=cmap(1),
                         label='Mean')
                ax3.bar(bin_edges1[:-1], -100 * hist1 / (hist + hist1), width=bin_width, align='edge', color=cmap(1),
                        alpha=1,
                        label='Halo (SEP)', facecolor='none', edgecolor=cmap(1))

                bin_width = (np.log10(Rbarea[mask_2016& mask&mask_cme].max()) - np.log10(Rbarea[mask_2016& mask&mask_cme].min())) / num_bins
                bins0 = np.arange(np.log10(Rbarea[mask_2016& mask&mask_cme].min()), np.log10(Rbarea[mask_2016& mask&mask_cme].max()) + bin_width,
                                  bin_width)
                hist, bin_edges = np.histogram(
                    np.log10(Rbarea[mask_2016 & mask & mask_cme & mask_sep & mask & maskAR]), bins=bins0)
                hist1, bin_edges1 = np.histogram(np.log10(Rbarea[mask & mask_sep1 & mask_2016 & maskAR]), bins=bins0)

                ax4.bar(bin_edges[:-1], 100 * hist / (hist + hist1), width=bin_width, align='edge', color=cmap(5),
                        alpha=0.3,
                        label='Halo (No SEP)', facecolor='none', edgecolor=cmap(5), hatch='//')
                ax4.plot(np.linspace(0, 1e4, 100) * 0 + np.log10(
                    Rbarea[mask_2016 & mask & mask_cme & mask_sep & mask & maskAR]).mean(), np.linspace(0, 1e4, 100),
                         linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5), label='Mean')
                ax4.plot(np.linspace(0, -1e4, 100) * 0 + np.log10(
                    Rbarea[mask & mask_sep1 & mask_2016 & maskAR]).mean(), np.linspace(0, -1e4, 100),
                         linestyle='--', alpha=1,
                         linewidth=3, color=cmap(1),
                         label='Mean')
                ax4.bar(bin_edges1[:-1], -100 * hist1 / (hist + hist1), width=bin_width, align='edge', color=cmap(1),
                        alpha=1,
                        label='Halo (SEP)', facecolor='none', edgecolor=cmap(1))

                bin_width = (fluxratio[mask_2016& mask&mask_cme].max() - fluxratio[mask_2016& mask&mask_cme].min()) / num_bins
                bins0 = np.arange(fluxratio[mask_2016& mask&mask_cme].min(), fluxratio[mask_2016& mask&mask_cme].max() + bin_width,
                                  bin_width)
                hist, bin_edges = np.histogram(
                    fluxratio[mask_2016 & mask & mask_cme & mask_sep & mask & maskAR], bins=bins0)
                hist1, bin_edges1 = np.histogram(fluxratio[mask & mask_sep1 & mask_2016 & maskAR], bins=bins0)

                ax5.bar(bin_edges[:-1], 100 * hist / (hist + hist1), width=bin_width, align='edge', color=cmap(5),
                        alpha=0.3,
                        label='Halo (No SEP)', facecolor='none', edgecolor=cmap(5), hatch='//')
                ax5.plot(np.linspace(0, 1e4, 100) * 0 + fluxratio[mask_2016 & mask & mask_cme & mask_sep & mask & maskAR].mean(), np.linspace(0, 1e4, 100),
                         linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5), label='Mean')
                ax5.plot(np.linspace(0, -1e4, 100) * 0 + fluxratio[mask & mask_sep1 & mask_2016 & maskAR].mean(), np.linspace(0, -1e4, 100),
                         linestyle='--', alpha=1,
                         linewidth=3, color=cmap(1),
                         label='Mean')
                ax5.bar(bin_edges1[:-1], -100 * hist1 / (hist + hist1), width=bin_width, align='edge', color=cmap(1),
                        alpha=1,
                        label='Halo (SEP)', facecolor='none', edgecolor=cmap(1))

                bin_width = (arearatio[mask_2016& mask&mask_cme].max() - arearatio[mask_2016& mask&mask_cme].min()) / num_bins
                bins0 = np.arange(arearatio[mask_2016& mask&mask_cme].min(), arearatio[mask_2016& mask&mask_cme].max() + bin_width,
                                  bin_width)
                hist, bin_edges = np.histogram(
                    arearatio[mask_2016 & mask & mask_cme & mask_sep & mask & maskAR], bins=bins0)
                hist1, bin_edges1 = np.histogram(arearatio[mask & mask_sep1 & mask_2016 & maskAR], bins=bins0)

                ax6.bar(bin_edges[:-1], 100 * hist / (hist + hist1), width=bin_width, align='edge', color=cmap(5),
                        alpha=0.3,
                        label='Halo (No SEP)', facecolor='none', edgecolor=cmap(5), hatch='//')
                ax6.plot(np.linspace(0, 1e4, 100) * 0 + arearatio[
                    mask_2016 & mask & mask_cme & mask_sep & mask & maskAR].mean(), np.linspace(0, 1e4, 100),
                         linestyle='--', alpha=1,
                         linewidth=3, color=cmap(5), label='Mean')
                ax6.plot(np.linspace(0, -1e4, 100) * 0 + arearatio[mask & mask_sep1 & mask_2016 & maskAR].mean(),
                         np.linspace(0, -1e4, 100),
                         linestyle='--', alpha=1,
                         linewidth=3, color=cmap(1),
                         label='Mean')
                ax6.bar(bin_edges1[:-1], -100 * hist1 / (hist + hist1), width=bin_width, align='edge', color=cmap(1),
                        alpha=1,
                        label='Halo (SEP)', facecolor='none', edgecolor=cmap(1))


# 设置新的刻度标签



ax1.set_ylabel('Count Rate [%]',fontsize=20)
ax4.set_ylabel('Count Rate [%]',fontsize=20)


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
yticks = ax1.get_yticks()
custom_labels = [int(abs(label)) for label in yticks]
ax1.set_yticklabels(custom_labels)
ax2.set_yticklabels(custom_labels)
ax3.set_yticklabels(custom_labels)
ax4.set_yticklabels(custom_labels)
ax5.set_yticklabels(custom_labels)
ax6.set_yticklabels(custom_labels)


ax1.set_yticklabels(custom_labels)
ax2.set_yticklabels(custom_labels)
ax3.set_yticklabels(custom_labels)
ax4.set_yticklabels(custom_labels)
ax5.set_yticklabels(custom_labels)
ax6.set_yticklabels(custom_labels)

ax1.set_xlabel('$\Phi_{AR}$ [Mx]',fontsize=20)
ax2.set_xlabel('$S_{AR}$ [cm$^{2}$]',fontsize=20)
ax3.set_xlabel('$\Delta\Phi_{ribbon}$ [Mx]',fontsize=20)
ax4.set_xlabel('$S_{ribbon}$ [cm$^{-2}$]',fontsize=20)
ax5.set_xlabel('$R_{\Phi}$ [%]',fontsize=20)
ax6.set_xlabel('$R_{S}$ [%]',fontsize=20)

ax1.set_xticks([22.0,22.50,23.0])
ax1.set_xticklabels(['$10^{22.0}$','$10^{22.5}$','$10^{23.0}$'])
ax2.set_xticks([19.5,20.0,20.5])
ax2.set_xticklabels(['$10^{19.5}$','$10^{20.0}$','$10^{20.5}$'])
ax3.set_xticks([21.0,21.5,22.0,22.5])
ax3.set_xticklabels(['$10^{21.0}$','$10^{21.5}$','$10^{22.0}$','$10^{22.5}$'])
ax4.set_xticks([18.5,19.0,19.5])
ax4.set_xticklabels(['$10^{18.5}$','$10^{19.0}$','$10^{19.5}$'])
ax5.set_xticks([20,30,40])
ax5.set_xticklabels(['$20$','$30$','$40$'])
ax6.set_xticks([20,30,40])
ax6.set_xticklabels(['$20$','$30$','$40$'])

ax1.text(0.01 ,1.01, r'$(a)$',transform=ax1.transAxes,color='black',fontsize=20)
ax2.text(0.01 ,1.01, r'$(b)$',transform=ax2.transAxes,color='black',fontsize=20)
ax3.text(0.01 ,1.01, r'$(c)$',transform=ax3.transAxes,color='black',fontsize=20)
ax4.text(0.01 ,1.01, r'$(d)$',transform=ax4.transAxes,color='black',fontsize=20)
ax5.text(0.01 ,1.01, r'$(e)$',transform=ax5.transAxes,color='black',fontsize=20)
ax6.text(0.01 ,1.01, r'$(f)$',transform=ax6.transAxes,color='black',fontsize=20)

ax1.legend(fontsize=13)
plt.show()