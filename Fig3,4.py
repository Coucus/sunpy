import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import pearsonr
import matplotlib as mpl
from scipy import stats
cmap = mpl.cm.get_cmap("viridis", 10)
smap = mpl.cm.get_cmap("spring",10)
amap=mpl.cm.get_cmap("cool",15)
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


fig8 = plt.figure(figsize=(18,12))
plt.subplots_adjust(hspace=0.3)
g1= fig8.add_subplot(2,3,1)
g2= fig8.add_subplot(2,3,2)
g3= fig8.add_subplot(2,3,3)
g4= fig8.add_subplot(2,3,4)
g5= fig8.add_subplot(2,3,5)
g6= fig8.add_subplot(2,3,6)
g1.grid(True, linestyle='-', alpha=0.3)
g2.grid(True, linestyle='-', alpha=0.3)
g3.grid(True, linestyle='-', alpha=0.3)
g4.grid(True, linestyle='-', alpha=0.3)
g5.grid(True, linestyle='-', alpha=0.3)
g6.grid(True, linestyle='-', alpha=0.3)

fig11= plt.figure(figsize=(18,12))
plt.subplots_adjust(hspace=0.3)
ax1= fig11.add_subplot(2,3,1)
ax2= fig11.add_subplot(2,3,2)
ax3= fig11.add_subplot(2,3,3)
ax4= fig11.add_subplot(2,3,4)
ax5= fig11.add_subplot(2,3,5)
ax6= fig11.add_subplot(2,3,6)

fig7 = plt.figure(figsize=(18,12))
plt.subplots_adjust(hspace=0.3)
a1= fig7.add_subplot(2,3,1)
a2= fig7.add_subplot(2,3,2)
a3= fig7.add_subplot(2,3,3)
a4= fig7.add_subplot(2,3,4)
a5= fig7.add_subplot(2,3,5)
a6= fig7.add_subplot(2,3,6)
a1.grid(True, linestyle='-', alpha=0.3)
a2.grid(True, linestyle='-', alpha=0.3)
a3.grid(True, linestyle='-', alpha=0.3)
a4.grid(True, linestyle='-', alpha=0.3)
a5.grid(True, linestyle='-', alpha=0.3)
a6.grid(True, linestyle='-', alpha=0.3)

for type in widthtype.unique():
    mask = widthtype == type
    if type ==2:
      for i in AR.unique():
            if i == 1:
                maskAR = AR != 0
                g1.scatter(E_total[mask_pho&mask_cme&mask&mask_sep&maskAR],flux[mask_pho&mask_cme&mask&mask_sep&maskAR],facecolor='none',marker='o',edgecolors=cmap(5),s=80,alpha=1)
                '''a1.scatter([],[],marker='o',facecolor='none',color='black',label='Single AR')
                a1.scatter([], [], marker='x',  color='black', label='Multiple AR')
                a1.scatter([], [], marker='^', facecolor='none', color='black', label='AR-Quiet')'''
                g1.scatter(E_total[mask_pho & mask_cme & mask & mask_sep1&maskAR],
                           flux[mask_pho & mask_cme & mask & mask_sep1&maskAR], color=cmap(1),s=80,marker='o',facecolor='none')
                g2.scatter(j_t[mask_pho & mask_cme & mask & mask_sep&maskAR], flux[mask_pho & mask_cme & mask & mask_sep&maskAR],marker='o',s=60,alpha=0.7,
                           facecolor='none', edgecolors=cmap(5))
                g2.scatter(j_t[mask_pho & mask_cme & mask & mask_sep1&maskAR], flux[mask_pho & mask_cme & mask & mask_sep1&maskAR],marker='o',s=80,facecolor='none',
                           alpha=1, edgecolors=cmap(1))
                g3.scatter(flux_hed[mask_pho & mask_cme & mask & mask_sep&maskAR], flux[mask_pho & mask_cme & mask & mask_sep&maskAR],s=60,alpha=0.7,marker='o',
                           facecolor='none', edgecolors=cmap(5))
                g3.scatter(flux_hed[mask_pho & mask_cme & mask & mask_sep1&maskAR],flux[mask_pho & mask_cme & mask & mask_sep1&maskAR],s=80,facecolor='none',marker='o',
                           alpha=1, color=cmap(1))
                g4.scatter(abs(alp[mask_pho & mask_cme & mask & mask_sep&maskAR]), flux[mask_pho & mask_cme & mask & mask_sep&maskAR],
                           facecolor='none', edgecolors=cmap(5),marker='o',s=60,alpha=0.7)
                g4.scatter(abs(alp[mask_pho & mask_cme & mask & mask_sep1&maskAR]),
                           flux[mask_pho & mask_cme & mask & mask_sep1&maskAR],facecolor='none',s=80, marker='o',
                           alpha=1, edgecolors=cmap(1))
                g5.scatter(Unsigned[mask_pho & mask_cme & mask & mask_sep&maskAR], flux[mask_pho & mask_cme & mask & mask_sep&maskAR],
                           facecolor='none', edgecolors=cmap(5),marker='o',s=60,alpha=0.7)
                g5.scatter(Unsigned[mask_pho & mask_cme & mask & mask_sep1&maskAR],
                           flux[mask_pho & mask_cme & mask & mask_sep1&maskAR],
                           alpha=1, color=cmap(1),marker='o',s=80,facecolor='none')
                g6.scatter(shear[mask_pho & mask_cme & mask & mask_sep&maskAR], flux[mask_pho & mask_cme & mask & mask_sep&maskAR],marker='o',s=60,
                           facecolor='none', edgecolors=cmap(5))
                g6.scatter(shear[mask_pho & mask_cme & mask & mask_sep1&maskAR], flux[mask_pho & mask_cme & mask & mask_sep1&maskAR],
                           alpha=1, color=cmap(1),marker='o',s=80,facecolor='none')
                num_bins = 10
                bin_width = (np.log10(E_total.max()) - np.log10(E_total.min())) / num_bins
                bins0 = np.arange(np.log10(E_total.min()), np.log10(E_total.max()) + bin_width, bin_width)
                hist, bin_edges = np.histogram(np.log10(E_total[mask_pho & mask_cme & mask & mask_sep&maskAR]), bins=bins0)
                hist1, bin_edges1 = np.histogram(np.log10(E_total[mask_pho & mask_cme & mask & mask_sep1&maskAR]), bins=bins0)
                ax1.bar(bin_edges[:-1], 100 * hist /len(E_total[mask_pho & mask_cme & mask & mask_sep&maskAR]), width=bin_width, align='edge', color=cmap(5), alpha=0.3,
                        label='Halo (No SEP) ', facecolor='none', edgecolor=cmap(5), hatch='//')
                ax1.bar(bin_edges1[:-1], 100 * hist1 / len(E_total[mask_pho & mask_cme & mask & mask_sep1&maskAR]), width=bin_width, align='edge', color=cmap(1), alpha=1,
                        label='Halo (SEP)', facecolor='none', edgecolor=cmap(1))
                bin_width = (np.log10(j_t.max()) - np.log10(j_t.min())) / num_bins
                bins0 = np.arange(np.log10(j_t.min()), np.log10(j_t.max()) + bin_width, bin_width)
                hist, bin_edges = np.histogram(np.log10(j_t[mask_pho & mask_cme & mask & mask_sep & maskAR]),
                                               bins=bins0)
                hist1, bin_edges1 = np.histogram(np.log10(j_t[mask_pho & mask_cme & mask & mask_sep1 & maskAR]),
                                                 bins=bins0)
                ax2.bar(bin_edges[:-1], 100 * hist / len(j_t[mask_pho & mask_cme & mask & mask_sep & maskAR]),
                        width=bin_width, align='edge', color=cmap(5), alpha=0.3,
                        label='Halo (No SEP) ', facecolor='none', edgecolor=cmap(5), hatch='//')
                ax2.bar(bin_edges1[:-1], 100 * hist1 / len(j_t[mask_pho & mask_cme & mask & mask_sep1 & maskAR]),
                        width=bin_width, align='edge', color=cmap(1), alpha=1,
                        label='Halo (SEP)', facecolor='none', edgecolor=cmap(1))
                bin_width = (np.log10(flux_hed.max()) - np.log10(flux_hed.min())) / num_bins
                bins0 = np.arange(np.log10(flux_hed.min()), np.log10(flux_hed.max()) + bin_width, bin_width)
                hist, bin_edges = np.histogram(np.log10(flux_hed[mask_pho & mask_cme & mask & mask_sep & maskAR]),
                                               bins=bins0)
                hist1, bin_edges1 = np.histogram(np.log10(flux_hed[mask_pho & mask_cme & mask & mask_sep1 & maskAR]),
                                                 bins=bins0)
                ax3.bar(bin_edges[:-1], 100 * hist / len(flux_hed[mask_pho & mask_cme & mask & mask_sep & maskAR]),
                        width=bin_width, align='edge', color=cmap(5), alpha=0.3,
                        label='Halo (No SEP) ', facecolor='none', edgecolor=cmap(5), hatch='//')
                ax3.bar(bin_edges1[:-1], 100 * hist1 / len(flux_hed[mask_pho & mask_cme & mask & mask_sep1 & maskAR]),
                        width=bin_width, align='edge', color=cmap(1), alpha=1,
                        label='Halo (SEP)', facecolor='none', edgecolor=cmap(1))
                bin_width = (np.log10(abs(alp)).max() -np.log10(abs(alp)).min()) / num_bins
                bins0 = np.arange(np.log10(abs(alp)).min(), np.log10(abs(alp)).max() + bin_width, bin_width)
                hist, bin_edges = np.histogram(np.log10(abs(alp[mask_pho & mask_cme & mask & mask_sep & maskAR])),
                                               bins=bins0)
                hist1, bin_edges1 = np.histogram(np.log10(abs(alp[mask_pho & mask_cme & mask & mask_sep1 & maskAR])),
                                                 bins=bins0)
                ax4.bar(bin_edges[:-1], 100 * hist / len(flux_hed[mask_pho & mask_cme & mask & mask_sep & maskAR]),
                        width=bin_width, align='edge', color=cmap(5), alpha=0.3,
                        label='Halo (No SEP) ', facecolor='none', edgecolor=cmap(5), hatch='//')
                ax4.bar(bin_edges1[:-1], 100 * hist1 / len(flux_hed[mask_pho & mask_cme & mask & mask_sep1 & maskAR]),
                        width=bin_width, align='edge', color=cmap(1), alpha=1,
                        label='Halo (SEP)', facecolor='none', edgecolor=cmap(1))
                bin_width = (np.log10(Unsigned.max()) - np.log10(Unsigned.min())) / num_bins
                bins0 = np.arange(np.log10(Unsigned.min()), np.log10(Unsigned.max()) + bin_width, bin_width)
                hist, bin_edges = np.histogram(np.log10(Unsigned[mask_pho & mask_cme & mask & mask_sep & maskAR]),
                                               bins=bins0)
                hist1, bin_edges1 = np.histogram(np.log10(Unsigned[mask_pho & mask_cme & mask & mask_sep1 & maskAR]),
                                                 bins=bins0)
                ax5.bar(bin_edges[:-1], 100 * hist / len(flux_hed[mask_pho & mask_cme & mask & mask_sep & maskAR]),
                        width=bin_width, align='edge', color=cmap(5), alpha=0.3,
                        label='Halo (No SEP) ', facecolor='none', edgecolor=cmap(5), hatch='//')
                ax5.bar(bin_edges1[:-1], 100 * hist1 / len(flux_hed[mask_pho & mask_cme & mask & mask_sep1 & maskAR]),
                        width=bin_width, align='edge', color=cmap(1), alpha=1,
                        label='Halo (SEP)', facecolor='none', edgecolor=cmap(1))
                bin_width = (shear.max() - shear.min()) / num_bins
                bins0 = np.arange(shear.min(), shear.max() + bin_width, bin_width)
                hist, bin_edges = np.histogram(shear[mask_pho & mask_cme & mask & mask_sep & maskAR],
                                               bins=bins0)
                hist1, bin_edges1 = np.histogram(shear[mask_pho & mask_cme & mask & mask_sep1 & maskAR],
                                                 bins=bins0)
                ax6.bar(bin_edges[:-1], 100 * hist / len(flux_hed[mask_pho & mask_cme & mask & mask_sep & maskAR]),
                        width=bin_width, align='edge', color=cmap(5), alpha=0.3,
                        label='Halo (No SEP) ', facecolor='none', edgecolor=cmap(5), hatch='//')
                ax6.bar(bin_edges1[:-1], 100 * hist1 / len(flux_hed[mask_pho & mask_cme & mask & mask_sep1 & maskAR]),
                        width=bin_width, align='edge', color=cmap(1), alpha=1,
                        label='Halo (SEP)', facecolor='none', edgecolor=cmap(1))
                print(len(E_total[mask_pho & mask_cme & mask & mask_sep&maskAR]),len(E_total[mask_pho & mask_cme & mask & mask_sep1&maskAR]))
            '''elif i==2:
                maskAR = AR == 2
                g1.scatter(E_total[mask_pho&mask_cme&mask&mask_sep&maskAR],flux[mask_pho&mask_cme&mask&mask_sep&maskAR],marker='x',s=60,color=cmap(5),alpha=0.7)
                g1.scatter(E_total[mask_pho & mask_cme & mask & mask_sep1&maskAR],flux[mask_pho & mask_cme & mask & mask_sep1&maskAR], color=cmap(1),marker='x',s=80)
                g2.scatter(j_t[mask_pho & mask_cme & mask & mask_sep & maskAR],
                           flux[mask_pho & mask_cme & mask & mask_sep & maskAR], marker='x', s=60, alpha=0.7, color=cmap(5))
                g2.scatter(j_t[mask_pho & mask_cme & mask & mask_sep1&maskAR], flux[mask_pho & mask_cme & mask & mask_sep1&maskAR],
                           marker='x', s=80,alpha=1, color=cmap(1))
                g3.scatter(flux_hed[mask_pho & mask_cme & mask & mask_sep & maskAR],
                           flux[mask_pho & mask_cme & mask & mask_sep & maskAR], s=60, alpha=0.7, marker='x',color=cmap(5))
                g3.scatter(flux_hed[mask_pho & mask_cme & mask & mask_sep1 & maskAR],
                           flux[mask_pho & mask_cme & mask & mask_sep1 & maskAR], s=80, marker='x',
                           alpha=1, color=cmap(1))
                g4.scatter(abs(alp[mask_pho & mask_cme & mask & mask_sep & maskAR]),
                           flux[mask_pho & mask_cme & mask & mask_sep & maskAR], color=cmap(5), marker='x', s=60, alpha=0.7)
                g4.scatter(abs(alp[mask_pho & mask_cme & mask & mask_sep1 & maskAR]),
                           flux[mask_pho & mask_cme & mask & mask_sep1 & maskAR], s=80, marker='x',
                           alpha=1,color=cmap(1))
                g5.scatter(Unsigned[mask_pho & mask_cme & mask & mask_sep & maskAR],
                           flux[mask_pho & mask_cme & mask & mask_sep & maskAR],color=cmap(5), marker='x', s=60, alpha=0.7)
                g5.scatter(Unsigned[mask_pho & mask_cme & mask & mask_sep1 & maskAR],
                           flux[mask_pho & mask_cme & mask & mask_sep1 & maskAR],
                           alpha=1, color=cmap(1), marker='x', s=80)
                g6.scatter(shear[mask_pho & mask_cme & mask & mask_sep & maskAR],
                           flux[mask_pho & mask_cme & mask & mask_sep & maskAR], marker='x', s=60,color=cmap(5))
                g6.scatter(shear[mask_pho & mask_cme & mask & mask_sep1 & maskAR],
                           flux[mask_pho & mask_cme & mask & mask_sep1 & maskAR],
                           alpha=1, color=cmap(1), marker='x', s=80)
            elif i == 3:
                maskAR = AR == 3
                g1.scatter(E_total[mask_pho&mask_cme&mask&mask_sep&maskAR],flux[mask_pho&mask_cme&mask&mask_sep&maskAR],facecolor='none',marker='^',s=60,edgecolors=cmap(5),alpha=0.7)
                g1.scatter(E_total[mask_pho & mask_cme & mask & mask_sep1&maskAR],
                           flux[mask_pho & mask_cme & mask & mask_sep1&maskAR], alpha=1, color=cmap(1),marker='^',s=80,facecolor='none')
                g2.scatter(j_t[mask_pho & mask_cme & mask & mask_sep & maskAR],
                           flux[mask_pho & mask_cme & mask & mask_sep & maskAR], marker='^', s=60, alpha=0.7,
                           facecolor='none', edgecolors=cmap(5))
                g2.scatter(j_t[mask_pho & mask_cme & mask & mask_sep1&maskAR], flux[mask_pho & mask_cme & mask & mask_sep1&maskAR],
                           marker='^', s=80,facecolor='none',
                           alpha=1, edgecolors=cmap(1))
                g3.scatter(flux_hed[mask_pho & mask_cme & mask & mask_sep & maskAR],
                           flux[mask_pho & mask_cme & mask & mask_sep & maskAR], s=60, alpha=0.7, marker='^',
                           facecolor='none', edgecolors=cmap(5))
                g3.scatter(flux_hed[mask_pho & mask_cme & mask & mask_sep1 & maskAR],
                           flux[mask_pho & mask_cme & mask & mask_sep1 & maskAR], s=80, facecolor='none', marker='^',
                           alpha=1, color=cmap(1))
                g4.scatter(abs(alp[mask_pho & mask_cme & mask & mask_sep & maskAR]),
                           flux[mask_pho & mask_cme & mask & mask_sep & maskAR],
                           facecolor='none', edgecolors=cmap(5), marker='^', s=60, alpha=0.7)
                g4.scatter(abs(alp[mask_pho & mask_cme & mask & mask_sep1 & maskAR]),
                           flux[mask_pho & mask_cme & mask & mask_sep1 & maskAR], facecolor='none', s=80, marker='^',
                           alpha=1, edgecolors=cmap(1))
                g5.scatter(Unsigned[mask_pho & mask_cme & mask & mask_sep & maskAR],
                           flux[mask_pho & mask_cme & mask & mask_sep & maskAR],
                           facecolor='none', edgecolors=cmap(5), marker='^', s=60, alpha=0.7)
                g5.scatter(Unsigned[mask_pho & mask_cme & mask & mask_sep1 & maskAR],
                           flux[mask_pho & mask_cme & mask & mask_sep1 & maskAR],
                           alpha=1, color=cmap(1), marker='^', s=80, facecolor='none')
                g6.scatter(shear[mask_pho & mask_cme & mask & mask_sep&maskAR], flux[mask_pho & mask_cme & mask & mask_sep&maskAR],
                           marker='^', s=60,
                           facecolor='none', edgecolors=cmap(5))
                g6.scatter(shear[mask_pho & mask_cme & mask & mask_sep1&maskAR], flux[mask_pho & mask_cme & mask & mask_sep1&maskAR],
                           alpha=1, color=cmap(1), marker='^', s=80, facecolor='none')'''
      corr_coefficient, p_value = pearsonr(np.log10(E_total[mask_pho & mask_cme & mask & mask_sep]),
                                           np.log10(flux[mask_pho & mask_cme & mask & mask_sep]))

      coefficients = np.polyfit(np.log10(E_total[mask_pho & mask_cme & mask & mask_sep]),
                                np.log10(flux[mask_pho & mask_cme & mask & mask_sep]), 1)
      polynomial = np.poly1d(coefficients)
      x_fit = np.linspace(np.log10(E_total[mask_pho & mask_cme & mask].min()),
                          np.log10(E_total[mask_pho & mask_cme & mask].max())+2, 100)
      y_fit = polynomial(x_fit)
      g1.plot(10 ** x_fit, 10 ** y_fit, color=amap(4), linestyle='--', alpha=0.3, linewidth=1.7,
              label='r={:.2f}-Halo (No SEP)'.format(corr_coefficient))
      corr_coefficient, p_value = pearsonr(np.log10(E_total[mask_pho & mask_cme & mask&mask_sep1]), np.log10(flux[mask_pho & mask_cme & mask&mask_sep1]))

      coefficients = np.polyfit(np.log10(E_total[mask_pho & mask_cme & mask&mask_sep1]), np.log10(flux[mask_pho & mask_cme & mask&mask_sep1]), 1)
      polynomial = np.poly1d(coefficients)
      y_fit = polynomial(x_fit)
      g1.plot(10**x_fit, 10**y_fit, color=amap(4), linestyle='-',alpha=0.3,linewidth=1.4,label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))


      coefficients = np.polyfit(np.log10(j_t[mask_pho & mask_cme & mask & mask_sep]),
                                np.log10(flux[mask_pho & mask_cme & mask & mask_sep]), 1)
      polynomial = np.poly1d(coefficients)
      x_fit = np.linspace(np.log10(j_t[mask_pho & mask_cme & mask].min()),
                          np.log10(j_t[mask_pho & mask_cme & mask].max()), 100)
      y_fit = polynomial(x_fit)
      g2.plot(10 ** x_fit, 10 ** y_fit, color=amap(4), linestyle='--', alpha=0.3, linewidth=1.7,
              label='r={:.2f}-Halo (No SEP)'.format(corr_coefficient))

      corr_coefficient, p_value = pearsonr(np.log10(j_t[mask_pho & mask_cme & mask & mask_sep1]),
                                           np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]))
      coefficients = np.polyfit(np.log10(j_t[mask_pho & mask_cme & mask & mask_sep1]),
                                np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]), 1)
      polynomial = np.poly1d(coefficients)
      y_fit = polynomial(x_fit)
      g2.plot(10 ** x_fit, 10 ** y_fit, color=amap(4), linestyle='-', alpha=0.3, linewidth=1.4,
              label='r={:.2f}-Halo (SEP)'.format(corr_coefficient))


      coefficients = np.polyfit(np.log10(flux_hed[mask_pho & mask_cme & mask & mask_sep]),
                                np.log10(flux[mask_pho & mask_cme & mask & mask_sep]), 1)
      polynomial = np.poly1d(coefficients)
      x_fit = np.linspace(np.log10(flux_hed[mask_pho & mask_cme & mask].min()),
                          np.log10(flux_hed[mask_pho & mask_cme & mask].max())+0.4, 100)
      y_fit = polynomial(x_fit)
      g3.plot(10 ** x_fit, 10 ** y_fit, color=amap(4), linestyle='--', alpha=0.3, linewidth=1.7,
              label='r={:.2f}-Halo (No SEP)'.format(corr_coefficient))

      corr_coefficient, p_value = pearsonr(np.log10(flux_hed[mask_pho & mask_cme & mask & mask_sep1]),
                                           np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]))

      coefficients = np.polyfit(np.log10(flux_hed[mask_pho & mask_cme & mask & mask_sep1]),
                                np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]), 1)
      polynomial = np.poly1d(coefficients)
      y_fit = polynomial(x_fit)
      g3.plot(10 ** x_fit, 10 ** y_fit, color=amap(4), linestyle='-', alpha=0.3, linewidth=1.4,
              label='r={:.2f}-Halo (SEP)'.format(corr_coefficient))
      corr_coefficient, p_value = pearsonr(np.log10(abs(alp[mask_pho & mask_cme & mask & mask_sep])),
                                           np.log10(flux[mask_pho & mask_cme & mask & mask_sep]))



      corr_coefficient, p_value = pearsonr(np.log10(Unsigned[mask_pho & mask_cme & mask & mask_sep1]),
                                           np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]))


      corr_coefficient, p_value = pearsonr(shear[mask_pho & mask_cme & mask & mask_sep1],
                                           np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]))
      for i in AR.unique():
            if i == 1:
                maskAR = AR != 0

                shapiro_stat1, shapiro_p1 = stats.shapiro(E_total[mask_pho&mask_cme&mask&mask_sep&maskAR])
                shapiro_stat2, shapiro_p2 = stats.shapiro(E_total[mask_pho & mask_cme & mask & mask_sep1&maskAR])
                print("第一组数据的Shapiro-Wilk检验结果: 统计量={}, p值={}".format(shapiro_stat1, shapiro_p1))
                print("第二组数据的Shapiro-Wilk检验结果: 统计量={}, p值={}".format(shapiro_stat2, shapiro_p2))
                a1.scatter(E_total[mask_pho&mask_cme&mask&mask_sep&maskAR],cmespeed[mask_pho&mask_cme&mask&mask_sep&maskAR],facecolor='none',marker='o',edgecolors=cmap(5),s=60,alpha=0.7)
                # 进行独立样本t检验
                u_stat, p_value1 = stats.mannwhitneyu(E_total[mask_pho&mask_cme&mask&mask_sep&maskAR], E_total[mask_pho & mask_cme & mask & mask_sep1&maskAR], alternative='two-sided')

                # 输出结果
                print("U统计量:", u_stat)
                print("p值:", p_value1)

                a1.scatter(E_total[mask_pho & mask_cme & mask & mask_sep1&maskAR],
                           cmespeed[mask_pho & mask_cme & mask & mask_sep1&maskAR], color=cmap(1),s=80,marker='o',facecolor='none')
                a1.text(0.02, 0.05, r'$P={:.3f}$'.format(p_value1), transform=a1.transAxes, color='blue', fontsize=20)

                a2.scatter(j_t[mask_pho & mask_cme & mask & mask_sep&maskAR], cmespeed[mask_pho & mask_cme & mask & mask_sep&maskAR],marker='o',s=60,alpha=0.7,
                           facecolor='none', edgecolors=cmap(5))
                a2.scatter(j_t[mask_pho & mask_cme & mask & mask_sep1&maskAR], cmespeed[mask_pho & mask_cme & mask & mask_sep1&maskAR],marker='o',s=80,facecolor='none',
                           alpha=1, edgecolors=cmap(1))
                u_stat, p_value2 = stats.mannwhitneyu(j_t[mask_pho & mask_cme & mask & mask_sep & maskAR],
                                                     j_t[mask_pho & mask_cme & mask & mask_sep1 & maskAR],
                                                     alternative='two-sided')

                # 输出结果
                print("U统计量:", u_stat)
                print("p值:", p_value2)
                u_stat, p_value3 = stats.mannwhitneyu(flux_hed[mask_pho & mask_cme & mask & mask_sep & maskAR],
                                                     flux_hed[mask_pho & mask_cme & mask & mask_sep1 & maskAR],
                                                     alternative='two-sided')

                # 输出结果
                print("U统计量:", u_stat)
                print("p值:", p_value3)
                u_stat, p_value4 = stats.mannwhitneyu(abs(alp[mask_pho & mask_cme & mask & mask_sep & maskAR]),
                                                     abs(alp[mask_pho & mask_cme & mask & mask_sep1 & maskAR]),
                                                     alternative='two-sided')

                # 输出结果
                print("U统计量:", u_stat)
                print("p值:", p_value4)
                u_stat, p_value5 = stats.mannwhitneyu(Unsigned[mask_pho & mask_cme & mask & mask_sep & maskAR],
                                                     Unsigned[mask_pho & mask_cme & mask & mask_sep1 & maskAR],
                                                     alternative='two-sided')

                # 输出结果
                print("U统计量:", u_stat)
                print("p值:", p_value5)
                u_stat, p_value6 = stats.mannwhitneyu(shear[mask_pho & mask_cme & mask & mask_sep & maskAR],
                                                     shear[mask_pho & mask_cme & mask & mask_sep1 & maskAR],
                                                     alternative='two-sided')

                # 输出结果
                print("U统计量:", u_stat)
                print("p值:", p_value6)
                a2.text(0.02, 0.05, r'$P={:.3f}$'.format(p_value2), transform=a2.transAxes, color='blue', fontsize=20)
                a3.text(0.02, 0.05, r'$P={:.3f}$'.format(p_value3), transform=a3.transAxes, color='blue', fontsize=20)
                a4.text(0.02, 0.05, r'$P={:.3f}$'.format(p_value4), transform=a4.transAxes, color='blue', fontsize=20)
                a5.text(0.02, 0.05, r'$P={:.3f}$'.format(p_value5), transform=a5.transAxes, color='blue', fontsize=20)
                a6.text(0.02, 0.05, r'$P={:.3f}$'.format(p_value6), transform=a6.transAxes, color='blue', fontsize=20)
                a3.scatter(flux_hed[mask_pho & mask_cme & mask & mask_sep&maskAR], cmespeed[mask_pho & mask_cme & mask & mask_sep&maskAR],s=60,alpha=0.7,marker='o',
                           facecolor='none', edgecolors=cmap(5))
                a3.scatter(flux_hed[mask_pho & mask_cme & mask & mask_sep1&maskAR],cmespeed[mask_pho & mask_cme & mask & mask_sep1&maskAR],s=80,facecolor='none',marker='o',
                           alpha=1, color=cmap(1))
                a4.scatter(abs(alp[mask_pho & mask_cme & mask & mask_sep&maskAR]), cmespeed[mask_pho & mask_cme & mask & mask_sep&maskAR],
                           facecolor='none', edgecolors=cmap(5),marker='o',s=60,alpha=0.7)
                a4.scatter(abs(alp[mask_pho & mask_cme & mask & mask_sep1&maskAR]),
                           cmespeed[mask_pho & mask_cme & mask & mask_sep1&maskAR],facecolor='none',s=80, marker='o',
                           alpha=1, edgecolors=cmap(1))
                a5.scatter(Unsigned[mask_pho & mask_cme & mask & mask_sep&maskAR], cmespeed[mask_pho & mask_cme & mask & mask_sep&maskAR],
                           facecolor='none', edgecolors=cmap(5),marker='o',s=60,alpha=0.7)
                a5.scatter(Unsigned[mask_pho & mask_cme & mask & mask_sep1&maskAR],
                           cmespeed[mask_pho & mask_cme & mask & mask_sep1&maskAR],
                           alpha=1, color=cmap(1),marker='o',s=80,facecolor='none')
                a6.scatter(shear[mask_pho & mask_cme & mask & mask_sep&maskAR], cmespeed[mask_pho & mask_cme & mask & mask_sep&maskAR],marker='o',s=60,
                           facecolor='none', edgecolors=cmap(5))
                a6.scatter(shear[mask_pho & mask_cme & mask & mask_sep1&maskAR], cmespeed[mask_pho & mask_cme & mask & mask_sep1&maskAR],
                           alpha=1, color=cmap(1),marker='o',s=80,facecolor='none')
            '''elif i==2:
                maskAR = AR == 2
                a1.scatter(E_total[mask_pho&mask_cme&mask&mask_sep&maskAR],cmespeed[mask_pho&mask_cme&mask&mask_sep&maskAR],marker='x',s=60,color=cmap(5),alpha=0.7)
                a1.scatter(E_total[mask_pho & mask_cme & mask & mask_sep1&maskAR],cmespeed[mask_pho & mask_cme & mask & mask_sep1&maskAR], color=cmap(1),marker='x',s=80)
                a2.scatter(j_t[mask_pho & mask_cme & mask & mask_sep & maskAR],
                           cmespeed[mask_pho & mask_cme & mask & mask_sep & maskAR], marker='x', s=60, alpha=0.7, color=cmap(5))
                a2.scatter(j_t[mask_pho & mask_cme & mask & mask_sep1&maskAR], cmespeed[mask_pho & mask_cme & mask & mask_sep1&maskAR],
                           marker='x', s=80,alpha=1, color=cmap(1))
                a3.scatter(flux_hed[mask_pho & mask_cme & mask & mask_sep & maskAR],
                           cmespeed[mask_pho & mask_cme & mask & mask_sep & maskAR], s=60, alpha=0.7, marker='x',color=cmap(5))
                a3.scatter(flux_hed[mask_pho & mask_cme & mask & mask_sep1 & maskAR],
                           cmespeed[mask_pho & mask_cme & mask & mask_sep1 & maskAR], s=80, marker='x',
                           alpha=1, color=cmap(1))
                a4.scatter(abs(alp[mask_pho & mask_cme & mask & mask_sep & maskAR]),
                           cmespeed[mask_pho & mask_cme & mask & mask_sep & maskAR], color=cmap(5), marker='x', s=60, alpha=0.7)
                a4.scatter(abs(alp[mask_pho & mask_cme & mask & mask_sep1 & maskAR]),
                           cmespeed[mask_pho & mask_cme & mask & mask_sep1 & maskAR], s=80, marker='x',
                           alpha=1,color=cmap(1))
                a5.scatter(Unsigned[mask_pho & mask_cme & mask & mask_sep & maskAR],
                           cmespeed[mask_pho & mask_cme & mask & mask_sep & maskAR],color=cmap(5), marker='x', s=60, alpha=0.7)
                a5.scatter(Unsigned[mask_pho & mask_cme & mask & mask_sep1 & maskAR],
                           cmespeed[mask_pho & mask_cme & mask & mask_sep1 & maskAR],
                           alpha=1, color=cmap(1), marker='x', s=80)
                a6.scatter(shear[mask_pho & mask_cme & mask & mask_sep & maskAR],
                           cmespeed[mask_pho & mask_cme & mask & mask_sep & maskAR], marker='x', s=60,color=cmap(5))
                a6.scatter(shear[mask_pho & mask_cme & mask & mask_sep1 & maskAR],
                           cmespeed[mask_pho & mask_cme & mask & mask_sep1 & maskAR],
                           alpha=1, color=cmap(1), marker='x', s=80)
            elif i == 3:
                maskAR = AR == 3
                a1.scatter(E_total[mask_pho&mask_cme&mask&mask_sep&maskAR],cmespeed[mask_pho&mask_cme&mask&mask_sep&maskAR],facecolor='none',marker='^',s=60,edgecolors=cmap(5),alpha=0.7)
                a1.scatter(E_total[mask_pho & mask_cme & mask & mask_sep1&maskAR],
                           cmespeed[mask_pho & mask_cme & mask & mask_sep1&maskAR], alpha=1, color=cmap(1),marker='^',s=80,facecolor='none')
                a2.scatter(j_t[mask_pho & mask_cme & mask & mask_sep & maskAR],
                           cmespeed[mask_pho & mask_cme & mask & mask_sep & maskAR], marker='^', s=60, alpha=0.7,
                           facecolor='none', edgecolors=cmap(5))
                a2.scatter(j_t[mask_pho & mask_cme & mask & mask_sep1&maskAR], cmespeed[mask_pho & mask_cme & mask & mask_sep1&maskAR],
                           marker='^', s=80,facecolor='none',
                           alpha=1, edgecolors=cmap(1))
                a3.scatter(flux_hed[mask_pho & mask_cme & mask & mask_sep & maskAR],
                           cmespeed[mask_pho & mask_cme & mask & mask_sep & maskAR], s=60, alpha=0.7, marker='^',
                           facecolor='none', edgecolors=cmap(5))
                a3.scatter(flux_hed[mask_pho & mask_cme & mask & mask_sep1 & maskAR],
                           cmespeed[mask_pho & mask_cme & mask & mask_sep1 & maskAR], s=80, facecolor='none', marker='^',
                           alpha=1, color=cmap(1))
                a4.scatter(abs(alp[mask_pho & mask_cme & mask & mask_sep & maskAR]),
                           cmespeed[mask_pho & mask_cme & mask & mask_sep & maskAR],
                           facecolor='none', edgecolors=cmap(5), marker='^', s=60, alpha=0.7)
                a4.scatter(abs(alp[mask_pho & mask_cme & mask & mask_sep1 & maskAR]),
                           cmespeed[mask_pho & mask_cme & mask & mask_sep1 & maskAR], facecolor='none', s=80, marker='^',
                           alpha=1, edgecolors=cmap(1))
                a5.scatter(Unsigned[mask_pho & mask_cme & mask & mask_sep & maskAR],
                           cmespeed[mask_pho & mask_cme & mask & mask_sep & maskAR],
                           facecolor='none', edgecolors=cmap(5), marker='^', s=60, alpha=0.7)
                a5.scatter(Unsigned[mask_pho & mask_cme & mask & mask_sep1 & maskAR],
                           cmespeed[mask_pho & mask_cme & mask & mask_sep1 & maskAR],
                           alpha=1, color=cmap(1), marker='^', s=80, facecolor='none')
                a6.scatter(shear[mask_pho & mask_cme & mask & mask_sep&maskAR], cmespeed[mask_pho & mask_cme & mask & mask_sep&maskAR],
                           marker='^', s=60,
                           facecolor='none', edgecolors=cmap(5))
                a6.scatter(shear[mask_pho & mask_cme & mask & mask_sep1&maskAR], cmespeed[mask_pho & mask_cme & mask & mask_sep1&maskAR],
                           alpha=1, color=cmap(1), marker='^', s=80, facecolor='none')'''

      corr_coefficient, p_value = pearsonr(np.log10(E_total[mask_pho & mask_cme & mask & mask_sep1]),
                                           np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]))


      corr_coefficient, p_value = pearsonr(np.log10(j_t[mask_pho & mask_cme & mask & mask_sep1]),
                                           np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]))


      corr_coefficient, p_value = pearsonr(np.log10(flux_hed[mask_pho & mask_cme & mask & mask_sep1]),
                                           np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]))


      corr_coefficient, p_value = pearsonr(np.log10(abs(alp[mask_pho & mask_cme & mask & mask_sep1])),
                                           np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]))


      corr_coefficient, p_value = pearsonr(np.log10(Unsigned[mask_pho & mask_cme & mask & mask_sep1]),
                                           np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]))


      corr_coefficient, p_value = pearsonr(shear[mask_pho & mask_cme & mask & mask_sep1],
                                           np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]))



ax1.set_xlabel('$E_{total}$ [erg cm$^{-1}$]',fontsize=20)
ax2.set_xlabel('$J_{total}$ [A]',fontsize=20)
ax3.set_xlabel('$\Phi_{HED}$ [Mx]',fontsize=20)
ax4.set_xlabel(r'$\alpha_{mean}$ [Mm$^{-1}$]',fontsize=20)
ax5.set_xlabel('$\Phi_{AR}$ [Mx]',fontsize=20)
ax6.set_xlabel('$\Psi$ [Deg]',fontsize=20)

g1.set_xlabel('$E_{total}$ [erg cm$^{-1}$]',fontsize=20)
g1.text(0.01 ,1.01, r'$(a)$',transform=g1.transAxes,color='black',fontsize=20)
g1.set_xscale('log')
g1.set_yscale('log')
g1.set_ylim(10**(-5.5),10**(-2.8))
g1.set_xlim(3e19,4e24)

g1.set_ylabel('$F_{sxr}$ [W m$^{2}$]',fontsize=20)
g1.legend(fontsize=10)

g2.set_xlabel('$J_{total}$ [A]',fontsize=20)
g2.text(0.01 ,1.01, r'$(b)$',transform=g2.transAxes,color='black',fontsize=20)
g2.set_yscale('log')
g2.set_xscale('log')
g2.set_xlim(3e9,6e13)
g2.set_ylim(10**(-5.5),10**(-2.8))
g2.legend(fontsize=10)

g3.set_xlabel('$\Phi_{HED}$ [Mx]',fontsize=20)
g3.text(0.01 ,1.01, r'$(c)$',transform=g3.transAxes,color='black',fontsize=20)
g3.set_xscale('log')
g3.set_xlim(1e17,4e22)
g3.set_yscale('log')
g3.set_ylim(10**(-5.5),10**(-2.8))
g3.legend(fontsize=10)


g4.set_xlabel(r'$\alpha_{mean}$ [Mm$^{-1}$]',fontsize=20)
g4.text(0.01 ,1.01, r'$(d)$',transform=g4.transAxes,color='black',fontsize=20)
g4.set_xscale('log')
g4.set_xlim(10**(-3.2),10**(0.15))
g4.set_ylabel('$F_{sxr}$ [W m$^{2}$]',fontsize=20)
g4.set_yscale('log')
g4.set_ylim(10**(-5.5),10**(-2.8))

g5.set_xlabel('$\Phi_{AR}$ [Mx]',fontsize=20)
g5.text(0.01 ,1.01, r'$(e)$',transform=g5.transAxes,color='black',fontsize=20)
g5.set_xscale('log')
g5.set_yscale('log')
g5.set_xlim(10**(21.9),10**(23.4))
g5.set_ylim(10**(-5.5),10**(-2.8))

g6.set_xlabel('$\Psi$ [Deg]',fontsize=20)
g6.text(0.01 ,1.01, r'$(f)$',transform=g6.transAxes,color='black',fontsize=20)
g6.set_yscale('log')
g6.set_ylim(10**(-5.5),10**(-2.8))
g6.set_xlim(30,80)


a1.set_xlabel('$E_{total}$ [erg cm$^{-1}$]',fontsize=20)
a1.plot(np.linspace(0,1e30,100)*0+3e21,np.linspace(0,1e30,100),linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
a1.set_xscale('log')
a1.text(3.5e21, 10 ** (2.48), r'$x$ = $3\times10^{21}$', fontsize=13,color=smap(1))
a1.text(0.01 ,1.01, r'$(a)$',transform=a1.transAxes,color='black',fontsize=20)
a1.set_ylabel('$CME\ speed\ $[km s$^{-1}$]',fontsize=20)
a1.set_yscale('log')
a1.set_ylim(10**(2.45),10**(3.55))
a1.set_yticks([10**(2.5),10**(3.0),10**(3.5)])
a1.set_yticklabels(['$10^{2.5}$','$10^{3.0}$','$10^{3.5}$'])
a1.set_xlim(3e19,4e24)
a1.text(10 ** (20.2), 10 ** (3.0), r'$y$ = {:.1f}'.format(900), fontsize=13,color=smap(1))
a1.plot(np.linspace(0,1e29,100),np.linspace(0,1e29,100)*0+900,linestyle='--',alpha=1,linewidth=1.8,color=smap(1))


a2.text(10e10, 10 ** (2.48), r'$x$ = $9\times10^{10}$', fontsize=13,color=smap(1))
a2.set_xlabel('$J_{total}$ [A]',fontsize=20)
a2.plot(np.linspace(0,1e30,100)*0+9e10,np.linspace(0,1e30,100),linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
a2.set_yscale('log')
a2.set_xscale('log')
a2.text(10 ** (9.8), 10 ** (3.0), r'$y$ = {:.1f}'.format(900), fontsize=13,color=smap(1))
a2.text(0.01 ,1.01, r'$(b)$',transform=a2.transAxes,color='black',fontsize=20)
a2.set_ylim(10**(2.45),10**(3.55))
a2.set_yticks([10**(2.5),10**(3.0),10**(3.5)])
a2.set_yticklabels(['$10^{2.5}$','$10^{3.0}$','$10^{3.5}$'])
a2.set_xlim(3e9,6e13)
a2.plot(np.linspace(0,1e29,100),np.linspace(0,1e29,100)*0+900,linestyle='--',alpha=1,linewidth=1.8,color=smap(1))


a3.set_xlabel('$\Phi_{HED}$ [Mx]',fontsize=20)
a3.text(3e19, 10 ** (2.48), r'$x$ = $3\times10^{19}$', fontsize=13,color=smap(1))
a3.plot(np.linspace(0,1e30,100)*0+2e19,np.linspace(0,1e30,100),linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
a3.set_xscale('log')
a3.text(0.01 ,1.01, r'$(c)$',transform=a3.transAxes,color='black',fontsize=20)
a3.set_yscale('log')
a3.text(10 ** (17.5), 10 ** (3.0), r'$y$ = {:.1f}'.format(900), fontsize=13,color=smap(1))
a3.set_ylim(10**(2.45),10**(3.55))
a3.set_yticks([10**(2.5),10**(3.0),10**(3.5)])
a3.set_yticklabels(['$10^{2.5}$','$10^{3.0}$','$10^{3.5}$'])
a3.set_xlim(1e17,4e22)
a3.plot(np.linspace(0,1e29,100),np.linspace(0,1e29,100)*0+900,linestyle='--',alpha=1,linewidth=1.8,color=smap(1))



a4.plot(np.linspace(0,1e2,100),np.linspace(0,1e2,100)*0+900,linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
a4.plot(np.linspace(0,1e4,100)*0+0.15,np.linspace(0,1e4,100),linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
a4.set_xlim(10**(-3.2),10**(0.15))
a4.set_ylim(10**(2.45),10**(3.55))
a4.text(0.01 ,1.01, r'$(d)$',transform=a4.transAxes,color='black',fontsize=20)
a4.text(0.16, 10 ** (2.48), r'$x$ = {:.2f}'.format(0.15), fontsize=13,color=smap(1))
a4.text(10 ** (-3.1), 10 ** (2.9), r'$y$ = {:.1f}'.format(900), fontsize=13,color=smap(1))
a4.set_xlabel(r'$\alpha_{mean}$ [Mm$^{-1}$]',fontsize=20)
a4.set_xscale('log')
a4.set_yscale('log')
a4.set_ylabel('$CME\ speed$ [km s$^{-1}$]',fontsize=20)
a4.set_ylim(10**(2.45),10**(3.55))
a4.set_yticks([10**(2.5),10**(3.0),10**(3.5)])
a4.set_yticklabels(['$10^{2.5}$','$10^{3.0}$','$10^{3.5}$'])



a5.plot(np.linspace(0,1e29,100),np.linspace(0,1e29,100)*0+900,linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
a5.plot(np.linspace(0,1e4,100)*0+10**(22.46),np.linspace(0,1e4,100),linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
a5.set_xlim(10**(21.9),10**(23.4))
a5.set_ylim(10**(2.45),10**(3.55))
a5.text(0.01 ,1.01, r'$(e)$',transform=a5.transAxes,color='black',fontsize=20)
a5.text(10 ** (22.50), 10 ** (2.48), r'$x$ = $3\times10^{22}$', fontsize=13,color=smap(1))
a5.text(10 ** (22.07), 10 ** (2.9), r'$y$ = {:.1f}'.format(900), fontsize=13,color=smap(1))
a5.set_xlabel('$\Phi_{AR}$ [Mx]',fontsize=20)
a5.set_xscale('log')
a5.set_yscale('log')
a5.set_ylim(10**(2.45),10**(3.55))
a5.set_yticks([10**(2.5),10**(3.0),10**(3.5)])
a5.set_yticklabels(['$10^{2.5}$','$10^{3.0}$','$10^{3.5}$'])



a6.plot(np.linspace(0,1e2,100),np.linspace(0,1e2,100)*0+900,linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
a6.plot(np.linspace(0,1e4,100)*0+66,np.linspace(0,1e4,100),linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
a6.set_xlim(30,80)
a6.set_ylim(10**(2.45),10**(3.55))
a6.text(0.01 ,1.01, r'$(f)$',transform=a6.transAxes,color='black',fontsize=20)
a6.text(68, 10 ** (2.48), r'$x = 66$', fontsize=13,color=smap(1))
a6.text(32, 10 ** (2.85), r'$y$ = {:.1f}'.format(900), fontsize=13,color=smap(1))
a6.set_xlabel('$\Psi$ [Deg]',fontsize=20)
a6.set_yscale('log')
a6.set_ylim(10**(2.45),10**(3.55))
a6.set_yticks([10**(2.5),10**(3.0),10**(3.5)])
a6.set_yticklabels(['$10^{2.5}$','$10^{3.0}$','$10^{3.5}$'])

a1.scatter([],[],marker='o',s=60,alpha=0.7,color=cmap(5),label='Halo (No SEP)',facecolor='none')
a1.scatter([],[],marker='o',s=60,alpha=1,color=cmap(1),label='Halo (SEP)',facecolor='none')
g1.scatter([],[],marker='o',s=60,alpha=0.7,color=cmap(5),label='Halo (No SEP)',facecolor='none')
g1.scatter([],[],marker='o',s=60,alpha=1,color=cmap(1),label='Halo (SEP)',facecolor='none')
a3.tick_params(axis='both', labelsize=20)
a2.tick_params(axis='both', labelsize=20)
a1.tick_params(axis='both', labelsize=20)
a4.tick_params(axis='both', labelsize=20)
a6.tick_params(axis='both', labelsize=20)
a5.tick_params(axis='both', labelsize=20)

g3.tick_params(axis='both', labelsize=20)
g2.tick_params(axis='both', labelsize=20)
g1.tick_params(axis='both', labelsize=20)
g4.tick_params(axis='both', labelsize=20)
g6.tick_params(axis='both', labelsize=20)
g5.tick_params(axis='both', labelsize=20)

a1.legend(fontsize=10.5)
g1.legend(fontsize=14)
plt.show()
