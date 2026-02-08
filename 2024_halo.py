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

df1 = pd.read_excel('/Users/duan/Desktop/Finalfig/SolarErupDB_Kazachenko2023_V3_back.xlsx')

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

mask_pho =  ~np.isnan(E_total)
mask_cme =  ~np.isnan(cmespeed)
mask_2016= df1['GOES Peak X-ray flux [W/m^2]']!=0
mask_sep = sep !=1
mask_sep1 = sep == 1

widthtype = pd.cut(width[mask_cme], bins=bins, labels=labels, right=False)
ratio = abs(alp[mask_pho &mask_cme])/Unsigned[mask_pho & mask_cme]
ratio1 = cmespeed[mask_pho &mask_cme]/abs(alp[mask_pho &mask_cme])
print(ratio1)

fig8 = plt.figure(figsize=(18,18))
g1= fig8.add_subplot(5,3,1)
g2= fig8.add_subplot(5,3,2)
g3= fig8.add_subplot(5,3,3)
g4= fig8.add_subplot(5,3,4)
g5= fig8.add_subplot(5,3,5)
g6= fig8.add_subplot(5,3,6)
g7= fig8.add_subplot(5,3,7)
g8= fig8.add_subplot(5,3,8)
g9= fig8.add_subplot(5,3,9)
g10= fig8.add_subplot(5,3,10)
g11= fig8.add_subplot(5,3,11)
g12= fig8.add_subplot(5,3,12)
g13= fig8.add_subplot(5,3,13)
g14= fig8.add_subplot(5,3,14)
g15= fig8.add_subplot(5,3,15)


fig7 = plt.figure(figsize=(18,18))
a1= fig7.add_subplot(5,3,1)
a2= fig7.add_subplot(5,3,2)
a3= fig7.add_subplot(5,3,3)
a4= fig7.add_subplot(5,3,4)
a5= fig7.add_subplot(5,3,5)
a6= fig7.add_subplot(5,3,6)
a7= fig7.add_subplot(5,3,7)
a8= fig7.add_subplot(5,3,8)
a9= fig7.add_subplot(5,3,9)
a10= fig7.add_subplot(5,3,10)
a11= fig7.add_subplot(5,3,11)
a12= fig7.add_subplot(5,3,12)
a13= fig7.add_subplot(5,3,13)
a14= fig7.add_subplot(5,3,14)
a15= fig7.add_subplot(5,3,15)



fig6= plt.figure(figsize=(18,18))
b1= fig6.add_subplot(5,3,1)
b2= fig6.add_subplot(5,3,2)
b3= fig6.add_subplot(5,3,3)
b4= fig6.add_subplot(5,3,4)
b5= fig6.add_subplot(5,3,5)
b6= fig6.add_subplot(5,3,6)
b7= fig6.add_subplot(5,3,7)
b8= fig6.add_subplot(5,3,8)
b9= fig6.add_subplot(5,3,9)
b10 = fig6.add_subplot(5,3,10)
b11 = fig6.add_subplot(5,3,11)
b12 = fig6.add_subplot(5,3,12)
b13 = fig6.add_subplot(5,3,13)
b14 = fig6.add_subplot(5,3,14)
b15 = fig6.add_subplot(5,3,15)
print(len(E_total[mask_pho&mask_sep1]))




for type in widthtype.unique():
    mask = widthtype == type
    if type ==2:
       '''
       coefficients = np.polyfit(np.log10(Unsigned[mask_pho & mask_cme & mask & mask_sep]), np.log10(abs(alp[mask_pho & mask_cme & mask & mask_sep])), 1)
       corr_coefficient_none, p_value_none = pearsonr(np.log10(Unsigned[mask_pho & mask_cme & mask & mask_sep]),
                                                      np.log10(abs(alp[mask_pho & mask_cme & mask & mask_sep])))
       polynomial = np.poly1d(coefficients)

       x_fit = np.linspace(np.log10(Unsigned[mask_pho& mask_cme].min()), np.log10(Unsigned[mask_pho&mask_cme].max()), 100)
       y_fit = polynomial(x_fit)
       k1.plot(10 ** x_fit, 10 ** y_fit, color=cmap(3), linestyle='--', alpha=0.6, linewidth=2,
                label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient_none))
       coefficients = np.polyfit(np.log10(Unsigned[mask_pho & mask_cme & mask & mask_sep1]),
                                 np.log10(abs(alp[mask_pho & mask_cme & mask & mask_sep1])), 1)
       corr_coefficient_sep, p_value_sep = pearsonr(np.log10(Unsigned[mask_pho & mask_cme & mask & mask_sep1]),
                                                      np.log10(abs(alp[mask_pho & mask_cme & mask & mask_sep1])))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       k1.plot(10 ** x_fit, 10 ** y_fit, color=cmap(1), linestyle='--', alpha=0.7, linewidth=1.8,
               label='r={:.2f}-Halo(SEP)'.format(corr_coefficient_sep))'''
       num_bins = 10
       bin_width = (np.log10(E_total[mask_pho&mask_cme].max()) - np.log10(E_total[mask_pho&mask_cme].min())) / num_bins
       bins = np.arange(np.log10(E_total[mask_pho].min()), np.log10(E_total[mask_pho].max()) + bin_width, bin_width)
       hist, bin_edges = np.histogram(np.log10(E_total[mask_pho&mask_cme&mask&mask_sep]), bins=bins)
       hist1, bin_edges1 = np.histogram(np.log10(E_total[mask_pho & mask_cme & mask&mask_sep1]), bins=bins)
       a1.scatter(E_total[mask_pho&mask_cme&mask&mask_sep],flux[mask_pho&mask_cme&mask&mask_sep],label='None SEP but Halo N=47',facecolor='none',edgecolors=cmap(3))
       '''coefficients = np.polyfit(np.log10(E_total[mask_pho & mask_cme & mask & mask_sep]),
                                 np.log10(flux[mask_pho & mask_cme & mask & mask_sep]), 1)
       corr_coefficient_none, p_value_none = pearsonr(np.log10(E_total[mask_pho & mask_cme & mask & mask_sep]),
                                                      np.log10(flux[mask_pho & mask_cme & mask & mask_sep]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(E_total[mask_pho & mask_cme].min()), np.log10(E_total[mask_pho & mask_cme].max()),
                           100)
       y_fit = polynomial(x_fit)
       a1.plot(10 ** x_fit, 10 ** y_fit, color=cmap(3), linestyle='--', alpha=0.5, linewidth=1.8,
               label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient_none))'''
       a1.scatter(E_total[mask_pho & mask_cme & mask&mask_sep1],flux[mask_pho & mask_cme & mask&mask_sep1],alpha=0.8,color=cmap(1),label='SEP N=25 (All Halo)')
       '''coefficients = np.polyfit(np.log10(E_total[mask_pho & mask_cme & mask & mask_sep1]),
                                 np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]), 1)
       corr_coefficient_sep, p_value_sep = pearsonr(np.log10(E_total[mask_pho & mask_cme & mask & mask_sep1]),
                                                      np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       a1.plot(10 ** x_fit, 10 ** y_fit, color=cmap(1), linestyle='--', alpha=0.6, linewidth=1.8,
               label='r={:.2f}-Halo(SEP)'.format(corr_coefficient_sep))'''
       g1.scatter(E_total[mask_pho & mask_cme & mask & mask_sep], cmespeed[mask_pho & mask_cme & mask & mask_sep],
                  label='None SEP but Halo N=47', facecolor='none', edgecolors=cmap(3))
       '''coefficients = np.polyfit(np.log10(E_total[mask_pho & mask_cme & mask & mask_sep]),
                                 np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep]), 1)
       corr_coefficient_none, p_value_none = pearsonr(np.log10(E_total[mask_pho & mask_cme & mask & mask_sep]),
                                                      np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(E_total[mask_pho & mask_cme].min()), np.log10(E_total[mask_pho & mask_cme].max()),
                           100)
       y_fit = polynomial(x_fit)
       g1.plot(10 ** x_fit, 10 ** y_fit, color=cmap(3), linestyle='--', alpha=0.5, linewidth=1.8,
               label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient_none))'''
       g1.scatter(E_total[mask_pho & mask_cme & mask & mask_sep1], cmespeed[mask_pho & mask_cme & mask & mask_sep1],
                  alpha=0.8, color=cmap(1), label='SEP N=25 (All Halo)')
       ''''coefficients = np.polyfit(np.log10(E_total[mask_pho & mask_cme & mask & mask_sep1]),
                                 np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]), 1)
       corr_coefficient_sep, p_value_sep = pearsonr(np.log10(E_total[mask_pho & mask_cme & mask & mask_sep1]),
                                                    np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       g1.plot(10 ** x_fit, 10 ** y_fit, color=cmap(1), linestyle='--', alpha=0.6, linewidth=1.8,
               label='r={:.2f}-Halo(SEP)'.format(corr_coefficient_sep))'''
       b1.bar(bin_edges[:-1], hist/47, width=bin_width, align='edge', color=cmap(3), alpha=0.4, label='None SEP but Halo N=47')
       b1.bar(bin_edges1[:-1], hist1/ 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4,
              label='SEP N=25 (All Halo)')
       '''b1.plot(np.linspace(0, 100) * 0 + np.log10(E_total[mask_pho&mask_cme&mask&mask_sep].mean()), np.linspace(0, 100), color=cmap(3),
                linestyle='--',alpha=0.5,label='Mean value={:.2g}'.format(E_total[mask_pho&mask_cme&mask&mask_sep].mean()))
       b1.plot(np.linspace(0, 100) * 0 + np.log10(E_total[mask_pho & mask_cme & mask & mask_sep].median()),
               np.linspace(0, 100), color=cmap(3),
               linestyle='-',alpha=0.5, label='Median value={:.2g}'.format(E_total[mask_pho & mask_cme & mask].median()))
       b1.plot(np.linspace(0, 100) * 0 + np.log10(E_total[mask_pho & mask_cme & mask&mask_sep1].mean()), np.linspace(0, 100),
               color=cmap(1),
               linestyle='--',alpha=0.5, label='Mean value={:.2g}'.format(E_total[mask_pho & mask_cme & mask_sep1].mean()))
       b1.plot(np.linspace(0, 100) * 0 + np.log10(E_total[mask_pho & mask_cme  & mask_sep1].median()),
               np.linspace(0, 100),
               color=cmap(1),
               linestyle='-', alpha=0.5,label='Median value={:.2g}'.format(E_total[mask_pho & mask_cme & mask].median()))'''
       bin_width = (np.log10(j_t[mask_pho].max()) - np.log10(j_t[mask_pho].min())) / num_bins
       bins = np.arange(np.log10(j_t[mask_pho&mask_cme].min()), np.log10(j_t[mask_pho&mask_sep&mask_cme].max()) + bin_width, bin_width)
       hist, bin_edges = np.histogram(np.log10(j_t[mask_pho&mask_cme&mask&mask_sep]), bins=bins)
       hist1, bin_edges1 = np.histogram(np.log10(j_t[mask_pho & mask & mask_cme&mask_sep1]), bins=bins)
       a2.scatter(j_t[mask_pho & mask_cme & mask & mask_sep], flux[mask_pho & mask_cme & mask & mask_sep], facecolor='none', edgecolors=cmap(3))
       '''coefficients = np.polyfit(np.log10(j_t[mask_pho & mask_cme & mask & mask_sep]),
                                 np.log10(flux[mask_pho & mask_cme & mask & mask_sep]), 1)
       corr_coefficient_none, p_value_none = pearsonr(np.log10(j_t[mask_pho & mask_cme & mask & mask_sep]),
                                                      np.log10(flux[mask_pho & mask_cme & mask & mask_sep]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(j_t[mask_pho & mask_cme].min()), np.log10(j_t[mask_pho & mask_cme].max()),
                           100)
       y_fit = polynomial(x_fit)
       a2.plot(10 ** x_fit, 10 ** y_fit, color=cmap(3), linestyle='--', alpha=0.5, linewidth=1.8,
               label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient_none))
       coefficients = np.polyfit(np.log10(j_t[mask_pho & mask_cme & mask & mask_sep1]),
                                 np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]), 1)
       corr_coefficient_sep, p_value_sep = pearsonr(np.log10(j_t[mask_pho & mask_cme & mask & mask_sep1]),
                                                      np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]))
       polynomial = np.poly1d(coefficients)

       y_fit = polynomial(x_fit)
       a2.plot(10 ** x_fit, 10 ** y_fit, color=cmap(1), linestyle='--', alpha=0.6, linewidth=1.8,
               label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient_sep))
       coefficients = np.polyfit(np.log10(j_t[mask_pho & mask_cme & mask & mask_sep]),
                                 np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep]), 1)
       corr_coefficient_none, p_value_none = pearsonr(np.log10(j_t[mask_pho & mask_cme & mask & mask_sep]),
                                                      np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep]))
       polynomial = np.poly1d(coefficients)

       y_fit = polynomial(x_fit)
       g2.plot(10 ** x_fit, 10 ** y_fit, color=cmap(3), linestyle='--', alpha=0.5, linewidth=1.8,
               label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient_none))
       coefficients = np.polyfit(np.log10(j_t[mask_pho & mask_cme & mask & mask_sep1]),
                                 np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(j_t[mask_pho & mask_cme & mask & mask_sep1]),
                                                      np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]))
       polynomial = np.poly1d(coefficients)

       y_fit = polynomial(x_fit)
       g2.plot(10 ** x_fit, 10 ** y_fit, color=cmap(1), linestyle='--', alpha=0.6, linewidth=1.8,
               label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))'''
       a2.scatter(j_t[mask_pho & mask_cme & mask & mask_sep1], flux[mask_pho & mask_cme & mask & mask_sep1],
                  alpha=0.8, color=cmap(1))
       g2.scatter(j_t[mask_pho & mask_cme & mask & mask_sep], cmespeed[mask_pho & mask_cme & mask & mask_sep],
                  facecolor='none', edgecolors=cmap(3))
       g2.scatter(j_t[mask_pho & mask_cme & mask & mask_sep1], cmespeed[mask_pho & mask_cme & mask & mask_sep1],
                  alpha=0.8, color=cmap(1))
       b2.bar(bin_edges[:-1], hist/47, width=bin_width, align='edge',color=cmap(3),alpha=0.4)
       b2.bar(bin_edges1[:-1], hist1/25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
       '''b2.plot(np.linspace(0,100)*0+np.log10(j_t[mask_pho&mask_cme&mask&mask_sep].mean()),np.linspace(0,100),color=cmap(3),linestyle='--',
               alpha=0.5,label='Mean value={:.2f}'.format(j_t[mask_pho&mask_cme&mask&mask_sep].mean()))
       b2.plot(np.linspace(0, 100) * 0 + np.log10(j_t[mask_pho & mask_cme & mask&mask_sep].median()), np.linspace(0, 100),
               color=cmap(3), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(j_t[mask_pho&mask_cme&mask&mask_sep].median()))
       b2.plot(np.linspace(0, 100) * 0 + np.log10(j_t[mask_pho & mask_cme & mask&mask_sep1].mean()), np.linspace(0, 100),
               color=cmap(1), linestyle='--',alpha=0.5,
               label='Mean value={:.2f}'.format(j_t[mask_pho & mask_cme & mask&mask_sep1].mean()))
       b2.plot(np.linspace(0, 100) * 0 + np.log10(j_t[mask_pho & mask_cme & mask&mask_sep1].median()), np.linspace(0, 100),
               color=cmap(1), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(j_t[mask_pho & mask_cme & mask&mask_sep1].median()))'''
       bin_width = (np.log10(flux_hed[mask_pho].max()) - np.log10(flux_hed[mask_pho ].min())) / num_bins
       bins = np.arange(np.log10(flux_hed[mask_pho &mask_cme].min()), np.log10(flux_hed[mask_pho &mask_cme].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(flux_hed[mask_pho&mask_cme&mask&mask_sep]), bins=bins)
       hist1, bin_edges1 = np.histogram(np.log10(flux_hed[mask_pho & mask_cme & mask&mask_sep1]), bins=bins)
       a3.scatter(flux_hed[mask_pho & mask_cme & mask & mask_sep], flux[mask_pho & mask_cme & mask & mask_sep],
                  facecolor='none', edgecolors=cmap(3))
       a3.scatter(flux_hed[mask_pho & mask_cme & mask & mask_sep1], flux[mask_pho & mask_cme & mask & mask_sep1],
                  alpha=0.8, color=cmap(1))
       g3.scatter(flux_hed[mask_pho & mask_cme & mask & mask_sep], cmespeed[mask_pho & mask_cme & mask & mask_sep],
                  facecolor='none', edgecolors=cmap(3))
       g3.scatter(flux_hed[mask_pho & mask_cme & mask & mask_sep1], cmespeed[mask_pho & mask_cme & mask & mask_sep1],
                  alpha=0.8, color=cmap(1))
       b3.bar(bin_edges[:-1], hist / 47, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       b3.bar(bin_edges1[:-1], hist1/ 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
       '''b3.plot(np.linspace(0, 100) * 0 + np.log10(flux_hed[mask_pho&mask_cme&mask&mask_sep].mean()), np.linspace(0, 100), color=cmap(3),
               linestyle='--',
               label='Mean value={:.2f}'.format(area_hed[mask_pho&mask_cme&mask&mask_sep].mean()))
       b3.plot(np.linspace(0, 100) * 0 + np.log10(flux_hed[mask_pho & mask_cme & mask].median()), np.linspace(0, 100),
               color=cmap(3), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(area_hed[mask_pho&mask_cme&mask&mask_sep].median()))
       b3.plot(np.linspace(0, 100) * 0 + np.log10(flux_hed[mask_pho & mask_cme & mask&mask_sep1].mean()), np.linspace(0, 100),
               color=cmap(1),linestyle='--',label='Mean value={:.2f}'.format(area_hed[mask_pho & mask_cme & mask_sep1].mean()))
       b3.plot(np.linspace(0, 100) * 0 + np.log10(flux_hed[mask_pho & mask_cme & mask_sep1].median()), np.linspace(0, 100),
               color=cmap(1), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(area_hed[mask_pho & mask_cme &mask_sep1].median()))'''
       bin_width = (np.log10(area_hed[mask_pho ].max()) - np.log10(area_hed[mask_pho ].min())) / num_bins
       bins = np.arange(np.log10(area_hed[mask_pho &mask_cme].min()),
                        np.log10(area_hed[mask_pho &mask_cme].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(area_hed[mask_pho&mask_cme&mask&mask_sep]), bins=bins)
       hist1, bin_edges1 = np.histogram(np.log10(area_hed[mask_pho &mask & mask_cme&mask_sep1]), bins=bins)
       a4.scatter(area_hed[mask_pho & mask_cme & mask & mask_sep], flux[mask_pho & mask_cme & mask & mask_sep],
                  facecolor='none', edgecolors=cmap(3))
       a4.scatter(area_hed[mask_pho & mask_cme & mask & mask_sep1], flux[mask_pho & mask_cme & mask & mask_sep1],
                  alpha=0.8, color=cmap(1))
       g4.scatter(area_hed[mask_pho & mask_cme & mask & mask_sep], cmespeed[mask_pho & mask_cme & mask & mask_sep],
                  facecolor='none', edgecolors=cmap(3))
       g4.scatter(area_hed[mask_pho & mask_cme & mask & mask_sep1], cmespeed[mask_pho & mask_cme & mask & mask_sep1],
                  alpha=0.8, color=cmap(1))
       b4.bar(bin_edges[:-1], hist / 47, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       b4.bar(bin_edges1[:-1], hist1 / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
       '''b4.plot(np.linspace(0, 100) * 0 + np.log10(area_hed[mask_pho&mask_cme&mask&mask_sep].mean()), np.linspace(0, 100), color=cmap(3),
               linestyle='--',
               label='Mean value={:.2f}'.format(area_hed[mask_pho&mask_cme&mask&mask_sep].mean()))
       b4.plot(np.linspace(0, 100) * 0 + np.log10(area_hed[mask_pho&mask_cme&mask&mask_sep].median()), np.linspace(0, 100),
               color=cmap(3), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(area_hed[mask_pho&mask_cme&mask&mask_sep].median()))
       b4.plot(np.linspace(0, 100) * 0 + np.log10(area_hed[mask_pho & mask_cme &mask_sep1].mean()), np.linspace(0, 100),
               color=cmap(1),
               linestyle='--',
               label='Mean value={:.2f}'.format(area_hed[mask_pho & mask_cme & mask_sep1].mean()))
       b4.plot(np.linspace(0, 100) * 0 + np.log10(area_hed[mask_pho & mask_cme & mask&mask_sep1].median()), np.linspace(0, 100),
               color=cmap(1), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(area_hed[mask_pho & mask_cme & mask_sep1].median()))'''
       bin_width = (np.log10(abs(alp[mask_pho]).max()) - np.log10(abs(alp[mask_pho]).min())) / num_bins
       bins = np.arange(np.log10(abs(alp[mask_pho]).min()),
                        np.log10(abs(alp[mask_pho]).max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(abs(alp[mask_pho&mask_cme&mask&mask_sep])), bins=bins)
       hist1, bin_edges1 = np.histogram(np.log10(abs(alp[mask_pho & mask_cme & mask&mask_sep1])), bins=bins)
       b5.bar(bin_edges[:-1], hist / 47, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       b5.bar(bin_edges1[:-1], hist1 / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
       a5.scatter(abs(alp[mask_pho & mask_cme & mask & mask_sep]), flux[mask_pho & mask_cme & mask & mask_sep],
                  facecolor='none', edgecolors=cmap(3))
       a5.scatter(abs(alp[mask_pho & mask_cme & mask & mask_sep1]), flux[mask_pho & mask_cme & mask & mask_sep1],
                  alpha=0.8, color=cmap(1))
       g5.scatter(abs(alp[mask_pho & mask_cme & mask & mask_sep]), cmespeed[mask_pho & mask_cme & mask & mask_sep],
                  facecolor='none', edgecolors=cmap(3))
       g5.scatter(abs(alp[mask_pho & mask_cme & mask & mask_sep1]), cmespeed[mask_pho & mask_cme & mask & mask_sep1],
                  alpha=0.8, color=cmap(1))
       '''b5.plot(np.linspace(0, 100) * 0 + abs(alp[mask_pho&mask_cme&mask&mask_sep]).mean(), np.linspace(0, 100), color=cmap(3),
               linestyle='--',
               label='Mean value={:.2f}'.format(abs(alp[mask_pho&mask_cme&mask&mask_sep]).mean()))
       b5.plot(np.linspace(0, 100) * 0 + abs(alp[mask_pho&mask_cme&mask&mask_sep].median()), np.linspace(0, 100),
               color=cmap(3), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(abs(alp[mask_pho&mask_cme&mask&mask_sep].median())))
       b5.plot(np.linspace(0, 100) * 0 + abs(alp[mask_pho & mask_cme & mask_sep1]).mean(), np.linspace(0, 100),
               color=cmap(1),
               linestyle='--',
               label='Mean value={:.2f}'.format(abs(alp[mask_pho & mask_cme & mask_sep1]).mean()))
       b5.plot(np.linspace(0, 100) * 0 + abs(alp[mask_pho & mask_cme &mask_sep1]).median(), np.linspace(0, 100),
               color=cmap(1), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(abs(alp[mask_pho & mask_cme & mask_sep1].median())))'''
       bin_width = (nl[mask_pho ].max() - nl[mask_pho ].min()) / num_bins
       bins = np.arange(nl[mask_pho & mask_sep].min(),
                        nl[mask_pho & mask_sep].max() + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(nl[mask_pho&mask_cme&mask&mask_sep], bins=bins)
       hist1, bin_edges1 = np.histogram(nl[mask_pho & mask_cme & mask&mask_sep1], bins=bins)
       b6.bar(bin_edges[:-1], hist / 47, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       b6.bar(bin_edges1[:-1], hist1 / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
       a6.scatter(nl[mask_pho & mask_cme & mask & mask_sep], flux[mask_pho & mask_cme & mask & mask_sep],
                  facecolor='none', edgecolors=cmap(3))
       a6.scatter(nl[mask_pho & mask_cme & mask & mask_sep1], flux[mask_pho & mask_cme & mask & mask_sep1],
                  alpha=0.8, color=cmap(1))
       g6.scatter(nl[mask_pho & mask_cme & mask & mask_sep], cmespeed[mask_pho & mask_cme & mask & mask_sep],
                  facecolor='none', edgecolors=cmap(3))
       g6.scatter(nl[mask_pho & mask_cme & mask & mask_sep1], cmespeed[mask_pho & mask_cme & mask & mask_sep1],
                  alpha=0.8, color=cmap(1))
       '''b6.plot(np.linspace(0, 100) * 0 + nl[mask_pho&mask_cme&mask&mask_sep].mean(), np.linspace(0, 100), color=cmap(3),
               linestyle='--',
               label='Mean value={:.2f}'.format(nl[mask_pho&mask_cme&mask&mask_sep].mean()))
       b6.plot(np.linspace(0, 100) * 0 + nl[mask_pho&mask_cme&mask&mask_sep].median(), np.linspace(0, 100),
               color=cmap(3), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(nl[mask_pho&mask_cme&mask&mask_sep].median()))
       b6.plot(np.linspace(0, 100) * 0 + nl[mask_pho & mask_cme & mask&mask_sep1].mean(), np.linspace(0, 100), color=cmap(1),
               linestyle='--',
               label='Mean value={:.2f}'.format(nl[mask_pho & mask_cme & mask&mask_sep1].mean()))
       b6.plot(np.linspace(0, 100) * 0 + nl[mask_pho & mask_cme & mask&mask_sep1].median(), np.linspace(0, 100),
               color=cmap(1), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(nl[mask_pho & mask_cme & mask_sep1].median()))'''
       bin_width = (np.log10(cmespeed[mask_pho ].max()) - np.log10(cmespeed[mask_pho ].min())) / num_bins
       bins = np.arange(np.log10(cmespeed[mask_pho &mask_cme].min()),
                        np.log10(cmespeed[mask_pho &mask_cme].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(cmespeed[mask_pho&mask_cme&mask&mask_sep]), bins=bins)
       hist1, bin_edges1 = np.histogram(np.log10(cmespeed[mask_pho & mask_cme & mask&mask_sep1]), bins=bins)
       b7.bar(bin_edges[:-1], hist / 47, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       a7.scatter(cmespeed[mask_pho & mask_cme & mask & mask_sep], flux[mask_pho & mask_cme & mask & mask_sep],
                  facecolor='none', edgecolors=cmap(3))
       a7.scatter(cmespeed[mask_pho & mask_cme & mask & mask_sep1], flux[mask_pho & mask_cme & mask & mask_sep1],
                  alpha=0.8, color=cmap(1))
       g7.scatter(flux[mask_pho & mask_cme & mask & mask_sep], cmespeed[mask_pho & mask_cme & mask & mask_sep],
                  facecolor='none', edgecolors=cmap(3))
       g7.scatter(flux[mask_pho & mask_cme & mask & mask_sep1], cmespeed[mask_pho & mask_cme & mask & mask_sep1],
                  alpha=0.8, color=cmap(1))
       '''b7.plot(np.linspace(0, 100) * 0 + np.log10(cmespeed[mask_pho&mask_cme&mask&mask_sep].mean()), np.linspace(0, 100), color=cmap(3),
               linestyle='--',
               label='Mean value={:.2f}'.format(cmespeed[mask_pho&mask_cme&mask&mask_sep].mean()))
       b7.plot(np.linspace(0, 100) * 0 + np.log10(cmespeed[mask_pho&mask_cme&mask&mask_sep].median()), np.linspace(0, 100),
               color=cmap(3), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(cmespeed[mask_pho&mask_cme&mask&mask_sep].median()))'''
       b7.bar(bin_edges1[:-1], hist1 / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
       '''b7.plot(np.linspace(0, 100) * 0 + np.log10(cmespeed[mask_pho & mask_cme & mask&mask_sep1].mean()), np.linspace(0, 100),
               color=cmap(1),
               linestyle='--',
               label='Mean value={:.2f}'.format(cmespeed[mask_pho & mask_cme & mask&mask_sep1].mean()))
       b7.plot(np.linspace(0, 100) * 0 + np.log10(cmespeed[mask_pho & mask_cme & mask&mask_sep1].median()), np.linspace(0, 100),
               color=cmap(1), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(cmespeed[mask_pho & mask_cme & mask_sep1].median()))'''
       bin_width = (np.log10(flux[mask_pho ].max()) - np.log10(flux[mask_pho ].min())) / num_bins
       bins = np.arange(np.log10(flux[mask_pho &mask_cme].min()),
                        np.log10(flux[mask_pho &mask_cme].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(flux[mask_pho&mask_cme&mask&mask_sep]), bins=bins)
       hist1, bin_edges1 = np.histogram(np.log10(flux[mask_pho & mask_cme & mask&mask_sep1]), bins=bins)
       a8.scatter(flux[mask_pho & mask_cme & mask & mask_sep], flux[mask_pho & mask_cme & mask & mask_sep],
                  facecolor='none', edgecolors=cmap(3))
       a8.scatter(flux[mask_pho & mask_cme & mask & mask_sep1], flux[mask_pho & mask_cme & mask & mask_sep1],
                  alpha=0.8, color=cmap(1))
       g8.scatter(cmespeed[mask_pho & mask_cme & mask & mask_sep], cmespeed[mask_pho & mask_cme & mask & mask_sep],
                  facecolor='none', edgecolors=cmap(3))
       g8.scatter(cmespeed[mask_pho & mask_cme & mask & mask_sep1], cmespeed[mask_pho & mask_cme & mask & mask_sep1],
                  alpha=0.8, color=cmap(1))
       b8.bar(bin_edges[:-1], hist / 47, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       '''b8.plot(np.linspace(0, 100) * 0 + np.log10(flux[mask_pho&mask_cme&mask&mask_sep].mean()), np.linspace(0, 100), color=cmap(3),
               linestyle='--',
               label='Mean value={:.2f}'.format(flux[mask_pho&mask_cme&mask&mask_sep].mean()))
       b8.plot(np.linspace(0, 100) * 0 + np.log10(flux[mask_pho&mask_cme&mask&mask_sep].median()), np.linspace(0, 100),
               color=cmap(3), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(flux[mask_pho&mask_cme&mask&mask_sep].median()))'''
       b8.bar(bin_edges1[:-1], hist1 / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
       '''b8.plot(np.linspace(0, 100) * 0 + np.log10(flux[mask_pho & mask_cme & mask&mask_sep1].mean()), np.linspace(0, 100),
               color=cmap(1),
               linestyle='--',
               label='Mean value={:.2f}'.format(flux[mask_pho & mask_cme & mask_sep1].mean()))
       b8.plot(np.linspace(0, 100) * 0 + np.log10(flux[mask_pho & mask_cme & mask&mask_sep1].median()), np.linspace(0, 100),
               color=cmap(1), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(flux[mask_pho & mask_cme & mask_sep1].median()))'''
       bin_width = (np.log10(Unsigned[mask_pho].max()) - np.log10(Unsigned[mask_pho].min())) / num_bins
       bins = np.arange(np.log10(Unsigned[mask_pho & mask_cme].min()),
                        np.log10(Unsigned[mask_pho & mask_cme].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(Unsigned[mask_pho & mask_cme & mask & mask_sep]), bins=bins)
       hist1, bin_edges1 = np.histogram(np.log10(Unsigned[mask_pho & mask_cme & mask & mask_sep1]), bins=bins)
       b9.bar(bin_edges[:-1], hist / 47, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       '''b9.plot(np.linspace(0, 100) * 0 + np.log10(Unsigned[mask_pho & mask_cme & mask & mask_sep].mean()),
               np.linspace(0, 100), color=cmap(3),
               linestyle='--',
               label='Mean value={:.2f}'.format(Unsigned[mask_pho&mask_cme&mask&mask_sep].mean()))'''
       a9.scatter(Unsigned[mask_pho & mask_cme & mask & mask_sep], flux[mask_pho & mask_cme & mask & mask_sep],
                  facecolor='none', edgecolors=cmap(3))
       a9.scatter(Unsigned[mask_pho & mask_cme & mask & mask_sep1], flux[mask_pho & mask_cme & mask & mask_sep1],
                  alpha=0.8, color=cmap(1))
       g9.scatter(Unsigned[mask_pho & mask_cme & mask & mask_sep], cmespeed[mask_pho & mask_cme & mask & mask_sep],
                  facecolor='none', edgecolors=cmap(3))
       g9.scatter(Unsigned[mask_pho & mask_cme & mask & mask_sep1], cmespeed[mask_pho & mask_cme & mask & mask_sep1],
                  alpha=0.8, color=cmap(1))
       '''b9.plot(np.linspace(0, 100) * 0 + np.log10(Unsigned[mask_pho & mask_cme & mask & mask_sep].median()),
               np.linspace(0, 100), color=cmap(3), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(Unsigned[mask_pho&mask_cme&mask&mask_sep].median()))'''
       b9.bar(bin_edges1[:-1], hist1 / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
       '''b9.plot(np.linspace(0, 100) * 0 + np.log10(Unsigned[mask_pho & mask_cme  & mask_sep1].mean()),
               np.linspace(0, 100),
               color=cmap(1),
               linestyle='--',
               label='Mean value={:.2f}'.format(Unsigned[mask_pho & mask_cme & mask & mask_sep1].mean()))
       b9.plot(np.linspace(0, 100) * 0 + np.log10(Unsigned[mask_pho & mask_cme & mask_sep1].median()),
               np.linspace(0, 100), color=cmap(1), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(Unsigned[mask_pho & mask_cme & mask_sep1].median()))'''
       bin_width = (np.log10(ratio.max()) - np.log10(ratio.min())) / num_bins
       bins = np.arange(np.log10(ratio.min()),
                        np.log10(ratio.max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(ratio[  mask & mask_sep]), bins=bins)
       hist1, bin_edges1 = np.histogram(np.log10(ratio[ mask & mask_sep1]), bins=bins)
       a10.scatter(ratio[mask & mask_sep], flux[mask_pho & mask_cme & mask & mask_sep],
                  facecolor='none', edgecolors=cmap(3))
       a10.scatter(ratio[mask & mask_sep1], flux[mask_pho & mask_cme & mask & mask_sep1],
                  alpha=0.8, color=cmap(1))
       g10.scatter(ratio[mask & mask_sep], cmespeed[mask_pho & mask_cme & mask & mask_sep],
                  facecolor='none', edgecolors=cmap(3))
       g10.scatter(ratio[mask & mask_sep1], cmespeed[mask_pho & mask_cme & mask & mask_sep1], alpha=0.8, color=cmap(1))
       b10.bar(bin_edges[:-1], hist / 47, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       '''b10.plot(np.linspace(0, 100) * 0 + np.log10(ratio[ mask & mask_sep].mean()),
               np.linspace(0, 100), color=cmap(3),
               linestyle='--',
               label='Mean value={:.2f}'.format(ratio[mask_sep& mask].mean()))
       b10.plot(np.linspace(0, 100) * 0 + np.log10(ratio[ mask & mask_sep].median()),
               np.linspace(0, 100), color=cmap(3), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(ratio[ mask&mask_sep].median()))'''
       b10.bar(bin_edges1[:-1], hist1 / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
       '''b10.plot(np.linspace(0, 100) * 0 + np.log10(ratio[ mask & mask_sep1].mean()),
               np.linspace(0, 100),
               color=cmap(1),
               linestyle='--',
               label='Mean value={:.2f}'.format(ratio[ mask & mask_sep1].mean()))
       b10.plot(np.linspace(0, 100) * 0 + np.log10(ratio[ mask & mask_sep1].median()),
               np.linspace(0, 100), color=cmap(1), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(ratio[mask_sep1& mask].median()))'''
       bin_width = (shear[mask_pho].max() - shear[mask_pho].min()) / num_bins
       bins = np.arange(shear[mask_pho & mask_cme].min(),
                       shear[mask_pho & mask_cme].max() + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(shear[mask_pho & mask_cme & mask & mask_sep], bins=bins)
       hist1, bin_edges1 = np.histogram(shear[mask_pho & mask_cme & mask & mask_sep1], bins=bins)
       a11.scatter(shear[mask_pho & mask_cme & mask & mask_sep], flux[mask_pho & mask_cme & mask & mask_sep],
                  facecolor='none', edgecolors=cmap(3))
       a11.scatter(shear[mask_pho & mask_cme & mask & mask_sep1], flux[mask_pho & mask_cme & mask & mask_sep1],
                  alpha=0.8, color=cmap(1))
       g11.scatter(shear[mask_pho & mask_cme & mask & mask_sep], cmespeed[mask_pho & mask_cme & mask & mask_sep],
                  facecolor='none', edgecolors=cmap(3))
       g11.scatter(shear[mask_pho & mask_cme & mask & mask_sep1], cmespeed[mask_pho & mask_cme & mask & mask_sep1],
                  alpha=0.8, color=cmap(1))
       b11.bar(bin_edges[:-1], hist / 47, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       '''b11.plot(np.linspace(0, 100) * 0 + shear[mask_pho & mask_cme & mask & mask_sep].mean(),
               np.linspace(0, 100), color=cmap(3),
               linestyle='--',
               label='Mean value={:.2f}'.format(shear[mask_pho & mask_cme & mask&mask_sep].mean()))
       b11.plot(np.linspace(0, 100) * 0 + shear[mask_pho & mask_cme & mask & mask_sep].median(),
               np.linspace(0, 100), color=cmap(3), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(shear[mask_pho & mask_cme & mask&mask_sep].median()))'''
       b11.bar(bin_edges1[:-1], hist1 / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
       '''b11.plot(np.linspace(0, 100) * 0 + shear[mask_pho & mask_cme  & mask_sep1].mean(),
               np.linspace(0, 100),
               color=cmap(1),
               linestyle='--',
               label='Mean value={:.2f}'.format(shear[mask_pho & mask_cme & mask_sep1].mean()))
       b11.plot(np.linspace(0, 100) * 0 + shear[mask_pho & mask_cme &  mask_sep1].median(),
               np.linspace(0, 100), color=cmap(1), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(shear[mask_pho & mask_cme & mask_sep1].median()))'''
       bin_width = (np.log10(uj_mean[mask_pho].max()) - np.log10(uj_mean[mask_pho].min())) / num_bins
       bins = np.arange(np.log10(uj_mean[mask_pho & mask_cme].min()),
                        np.log10(uj_mean[mask_pho & mask_cme].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(uj_mean[mask_pho & mask_cme & mask & mask_sep]), bins=bins)
       hist1, bin_edges1 = np.histogram(np.log10(uj_mean[mask_pho & mask_cme & mask & mask_sep1]), bins=bins)
       a12.scatter(uj_mean[mask_pho & mask_cme & mask & mask_sep], flux[mask_pho & mask_cme & mask & mask_sep],
                  facecolor='none', edgecolors=cmap(3))
       a12.scatter(uj_mean[mask_pho & mask_cme & mask & mask_sep1], flux[mask_pho & mask_cme & mask & mask_sep1],
                  alpha=0.8, color=cmap(1))
       g12.scatter(uj_mean[mask_pho & mask_cme & mask & mask_sep], cmespeed[mask_pho & mask_cme & mask & mask_sep],facecolor='none', edgecolors=cmap(3))
       g12.scatter(uj_mean[mask_pho & mask_cme & mask & mask_sep1], cmespeed[mask_pho & mask_cme & mask & mask_sep1],
                  alpha=0.8, color=cmap(1))
       b12.bar(bin_edges[:-1], hist / 47, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       '''b12.plot(np.linspace(0, 100) * 0 + np.log10(uj_mean[mask_pho & mask_cme & mask & mask_sep].mean()),
               np.linspace(0, 100), color=cmap(3),
               linestyle='--',
               label='Mean value={:.2f}'.format(uj_mean[mask_pho & mask_cme & mask_sep&mask].mean()))
       b12.plot(np.linspace(0, 100) * 0 + np.log10(uj_mean[mask_pho & mask_cme & mask & mask_sep].median()),
               np.linspace(0, 100), color=cmap(3), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(uj_mean[mask_pho & mask_cme & mask&mask_sep].median()))'''
       b12.bar(bin_edges1[:-1], hist1 / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
       '''b12.plot(np.linspace(0, 100) * 0 + np.log10(uj_mean[mask_pho & mask_cme  & mask_sep1].mean()),
               np.linspace(0, 100),
               color=cmap(1),
               linestyle='--',
               label='Mean value={:.2f}'.format(uj_mean[mask_pho & mask_cme & mask_sep1].mean()))
       b12.plot(np.linspace(0, 100) * 0 + np.log10(uj_mean[mask_pho & mask_cme  & mask_sep1].median()),
               np.linspace(0, 100), color=cmap(1), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(uj_mean[mask_pho & mask_cme & mask_sep1].median()))'''
       bin_width = (np.log10(uhc_mean[mask_pho].max()) - np.log10(uhc_mean[mask_pho].min())) / num_bins
       bins = np.arange(np.log10(uhc_mean[mask_pho & mask_cme].min()),
                        np.log10(uhc_mean[mask_pho & mask_cme].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(uhc_mean[mask_pho & mask_cme & mask & mask_sep]), bins=bins)
       hist1, bin_edges1 = np.histogram(np.log10(uhc_mean[mask_pho & mask_cme & mask & mask_sep1]), bins=bins)
       a13.scatter(uhc_mean[mask_pho & mask_cme & mask & mask_sep], flux[mask_pho & mask_cme & mask & mask_sep],
                  facecolor='none', edgecolors=cmap(3))
       a13.scatter(uhc_mean[mask_pho & mask_cme & mask & mask_sep1], flux[mask_pho & mask_cme & mask & mask_sep1],
                  alpha=0.8, color=cmap(1))
       g13.scatter(uhc_mean[mask_pho & mask_cme & mask & mask_sep], cmespeed[mask_pho & mask_cme & mask & mask_sep],facecolor='none', edgecolors=cmap(3))
       g13.scatter(uhc_mean[mask_pho & mask_cme & mask & mask_sep1], cmespeed[mask_pho & mask_cme & mask & mask_sep1],
                  alpha=0.8, color=cmap(1))
       b13.bar(bin_edges[:-1], hist / 47, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       '''b13.plot(np.linspace(0, 100) * 0 + np.log10(uhc_mean[mask_pho & mask_cme & mask & mask_sep].mean()),
                np.linspace(0, 100), color=cmap(3),
                linestyle='--',
                label='Mean value={:.2f}'.format(uhc_mean[mask_pho & mask_cme & mask&mask_sep].mean()))
       b13.plot(np.linspace(0, 100) * 0 + np.log10(uhc_mean[mask_pho & mask_cme & mask & mask_sep].median()),
                np.linspace(0, 100), color=cmap(3), linestyle='-',alpha=0.5,
                label='Median value={:.2f}'.format(uhc_mean[mask_pho & mask_cme & mask&mask_sep].median()))'''
       b13.bar(bin_edges1[:-1], hist1 / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
       '''b13.plot(np.linspace(0, 100) * 0 + np.log10(uhc_mean[mask_pho & mask_cme  & mask_sep1].mean()),
                np.linspace(0, 100),
                color=cmap(1),
                linestyle='--',
                label='Mean value={:.2f}'.format(uhc_mean[mask_pho & mask_cme  & mask_sep1].mean()))
       b13.plot(np.linspace(0, 100) * 0 + np.log10(uhc_mean[mask_pho & mask_cme  & mask_sep1].median()),
                np.linspace(0, 100), color=cmap(1), linestyle='-',alpha=0.5,
                label='Median value={:.2f}'.format(uhc_mean[mask_pho & mask_cme & mask_sep1].median()))'''
       bin_width = (np.log10(hc_total[mask_pho].max()) - np.log10(hc_total[mask_pho].min())) / num_bins
       bins = np.arange(np.log10(hc_total[mask_pho & mask_cme].min()),
                        np.log10(hc_total[mask_pho & mask_cme].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(hc_total[mask_pho & mask_cme & mask & mask_sep]), bins=bins)
       hist1, bin_edges1 = np.histogram(np.log10(hc_total[mask_pho & mask_cme & mask & mask_sep1]), bins=bins)
       a14.scatter(hc_total[mask_pho & mask_cme & mask & mask_sep], flux[mask_pho & mask_cme & mask & mask_sep],
                  facecolor='none', edgecolors=cmap(3))
       a14.scatter(hc_total[mask_pho & mask_cme & mask & mask_sep1], flux[mask_pho & mask_cme & mask & mask_sep1],
                  alpha=0.8, color=cmap(1))
       g14.scatter(hc_total[mask_pho & mask_cme & mask & mask_sep], cmespeed[mask_pho & mask_cme & mask & mask_sep],facecolor='none', edgecolors=cmap(3))
       g14.scatter(hc_total[mask_pho & mask_cme & mask & mask_sep1], cmespeed[mask_pho & mask_cme & mask & mask_sep1],alpha=0.8, color=cmap(1))
       b14.bar(bin_edges[:-1], hist / 47, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       '''b14.plot(np.linspace(0, 100) * 0 + np.log10(hc_total[mask_pho & mask_cme & mask & mask_sep].mean()),
                np.linspace(0, 100), color=cmap(3),
                linestyle='--',
                label='Mean value={:.2f}'.format(hc_total[mask_pho & mask_cme & mask&mask_sep].mean()))
       b14.plot(np.linspace(0, 100) * 0 + np.log10(hc_total[mask_pho & mask_cme & mask & mask_sep].median()),
                np.linspace(0, 100), color=cmap(3), linestyle='-',alpha=0.5,
                label='Median value={:.2f}'.format(hc_total[mask_pho & mask_cme & mask&mask_sep].median()))'''
       b14.bar(bin_edges1[:-1], hist1 / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
       '''b14.plot(np.linspace(0, 100) * 0 + np.log10(hc_total[mask_pho & mask_cme &  mask_sep1].mean()),
                np.linspace(0, 100),
                color=cmap(1),
                linestyle='--',
                label='Mean value={:.2f}'.format(hc_total[mask_pho & mask_cme &  mask_sep1].mean()))
       b14.plot(np.linspace(0, 100) * 0 + np.log10(hc_total[mask_pho & mask_cme &  mask_sep1].median()),
                np.linspace(0, 100), color=cmap(1), linestyle='-',alpha=0.5,
                label='Median value={:.2f}'.format(hc_total[mask_pho & mask_cme & mask_sep1].median()))'''
       bin_width = (np.log10(gbh_mean[mask_pho].max()) - np.log10(gbh_mean[mask_pho].min())) / num_bins
       bins = np.arange(np.log10(gbh_mean[mask_pho & mask_cme].min()),
                        np.log10(gbh_mean[mask_pho & mask_cme].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(gbh_mean[mask_pho & mask_cme & mask & mask_sep]), bins=bins)
       hist1, bin_edges1 = np.histogram(np.log10(gbh_mean[mask_pho & mask_cme & mask & mask_sep1]), bins=bins)
       a15.scatter(gbh_mean[mask_pho & mask_cme & mask & mask_sep], flux[mask_pho & mask_cme & mask & mask_sep],
                  facecolor='none', edgecolors=cmap(3))
       a15.scatter(gbh_mean[mask_pho & mask_cme & mask & mask_sep1], flux[mask_pho & mask_cme & mask & mask_sep1],
                  alpha=0.8, color=cmap(1))
       g15.scatter(gbh_mean[mask_pho & mask_cme & mask & mask_sep], cmespeed[mask_pho & mask_cme & mask & mask_sep],facecolor='none', edgecolors=cmap(3))
       g15.scatter(gbh_mean[mask_pho & mask_cme & mask & mask_sep1], cmespeed[mask_pho & mask_cme & mask & mask_sep1],
                  alpha=0.8, color=cmap(1))
       b15.bar(bin_edges[:-1], hist / 47, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       '''b15.plot(np.linspace(0, 100) * 0 + np.log10(gbh_mean[mask_pho & mask_cme & mask & mask_sep].mean()),
                np.linspace(0, 100), color=cmap(3),
                linestyle='--',
                label='Mean value={:.2f}'.format(gbh_mean[mask_pho & mask_cme & mask&mask_sep].mean()))
       b15.plot(np.linspace(0, 100) * 0 + np.log10(gbh_mean[mask_pho & mask_cme & mask & mask_sep].median()),
                np.linspace(0, 100), color=cmap(3), linestyle='-',alpha=0.5,
                label='Median value={:.2f}'.format(gbh_mean[mask_pho & mask_cme & mask].median()))'''
       b15.bar(bin_edges1[:-1], hist1 / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
       '''b15.plot(np.linspace(0, 100) * 0 + np.log10(gbh_mean[mask_pho & mask_cme & mask & mask_sep1].mean()),
                np.linspace(0, 100),
                color=cmap(1),
                linestyle='--',
                label='Mean value={:.2f}'.format(gbh_mean[mask_pho & mask_cme & mask_sep1].mean()))
       b15.plot(np.linspace(0, 100) * 0 + np.log10(gbh_mean[mask_pho & mask_cme & mask & mask_sep1].median()),
                np.linspace(0, 100), color=cmap(1), linestyle='-',alpha=0.5,
                label='Median value={:.2f}'.format(gbh_mean[mask_pho & mask_cme & mask_sep1].median()))

       coefficients = np.polyfit(np.log10(flux_hed[mask_pho & mask_cme & mask & mask_sep]),
                                 np.log10(flux[mask_pho & mask_cme & mask & mask_sep]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(flux_hed[mask_pho & mask_cme & mask & mask_sep]),
                                                      np.log10(flux[mask_pho & mask_cme & mask & mask_sep]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(flux_hed[mask_pho & mask_cme].min()), np.log10(flux_hed[mask_pho & mask_cme].max()),
                           100)
       y_fit = polynomial(x_fit)
       a3.plot(10 ** x_fit, 10 ** y_fit, color=cmap(3), linestyle='--', alpha=0.5, linewidth=1.8,
               label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(flux_hed[mask_pho & mask_cme & mask & mask_sep1]),
                                 np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(flux_hed[mask_pho & mask_cme & mask & mask_sep1]),
                                            np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       a3.plot(10 ** x_fit, 10 ** y_fit, color=cmap(1), linestyle='--', alpha=0.6, linewidth=1.8,
               label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(flux_hed[mask_pho & mask_cme & mask & mask_sep]),
                                 np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(flux_hed[mask_pho & mask_cme & mask & mask_sep]),
                                            np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       g3.plot(10 ** x_fit, 10 ** y_fit, color=cmap(3), linestyle='--', alpha=0.5, linewidth=1.8,
               label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(flux_hed[mask_pho & mask_cme & mask & mask_sep1]),
                                 np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(flux_hed[mask_pho & mask_cme & mask & mask_sep1]),
                                            np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       g3.plot(10 ** x_fit, 10 ** y_fit, color=cmap(1), linestyle='--', alpha=0.6, linewidth=1.8,
               label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))

       coefficients = np.polyfit(np.log10(area_hed[mask_pho & mask_cme & mask & mask_sep]),
                                 np.log10(flux[mask_pho & mask_cme & mask & mask_sep]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(area_hed[mask_pho & mask_cme & mask & mask_sep]),
                                            np.log10(flux[mask_pho & mask_cme & mask & mask_sep]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(area_hed[mask_pho & mask_cme].min()), np.log10(area_hed[mask_pho & mask_cme].max()),
                           100)
       y_fit = polynomial(x_fit)
       a4.plot(10 ** x_fit, 10 ** y_fit, color=cmap(3), linestyle='--', alpha=0.5, linewidth=1.8,
               label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(area_hed[mask_pho & mask_cme & mask & mask_sep1]),
                                 np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(area_hed[mask_pho & mask_cme & mask & mask_sep1]),
                                            np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       a4.plot(10 ** x_fit, 10 ** y_fit, color=cmap(1), linestyle='--', alpha=0.6, linewidth=1.8,
               label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(area_hed[mask_pho & mask_cme & mask & mask_sep]),
                                 np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(area_hed[mask_pho & mask_cme & mask & mask_sep]),
                                            np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       g4.plot(10 ** x_fit, 10 ** y_fit, color=cmap(3), linestyle='--', alpha=0.5, linewidth=1.8,
               label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(area_hed[mask_pho & mask_cme & mask & mask_sep1]),
                                 np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(area_hed[mask_pho & mask_cme & mask & mask_sep1]),
                                            np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       g4.plot(10 ** x_fit, 10 ** y_fit, color=cmap(1), linestyle='--', alpha=0.6, linewidth=1.8,
               label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))

       coefficients = np.polyfit(np.log10(abs(alp[mask_pho & mask_cme & mask & mask_sep])),
                                 np.log10(flux[mask_pho & mask_cme & mask & mask_sep]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(abs(alp[mask_pho & mask_cme & mask & mask_sep])),
                                            np.log10(flux[mask_pho & mask_cme & mask & mask_sep]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(abs(alp[mask_pho & mask_cme]).min()), np.log10(abs(alp[mask_pho & mask_cme].max())),
                           100)
       y_fit = polynomial(x_fit)
       a5.plot(10 ** x_fit, 10 ** y_fit, color=cmap(3), linestyle='--', alpha=0.5, linewidth=1.8,
               label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(abs(alp[mask_pho & mask_cme & mask & mask_sep1])),
                                 np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(abs(alp[mask_pho & mask_cme & mask & mask_sep1])),
                                            np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       a5.plot(10 ** x_fit, 10 ** y_fit, color=cmap(1), linestyle='--', alpha=0.6, linewidth=1.8,
               label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(abs(alp[mask_pho & mask_cme & mask & mask_sep])),
                                 np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(abs(alp[mask_pho & mask_cme & mask & mask_sep])),
                                            np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       g5.plot(10 ** x_fit, 10 ** y_fit, color=cmap(3), linestyle='--', alpha=0.5, linewidth=1.8,
               label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(abs(alp[mask_pho & mask_cme & mask & mask_sep1])),
                                 np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(abs(alp[mask_pho & mask_cme & mask & mask_sep1])),
                                            np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       g5.plot(10 ** x_fit, 10 ** y_fit, color=cmap(1), linestyle='--', alpha=0.6, linewidth=1.8,
               label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))

       coefficients = np.polyfit(np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep]),
                                 np.log10(flux[mask_pho & mask_cme & mask & mask_sep]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep]),
                                            np.log10(flux[mask_pho & mask_cme & mask & mask_sep]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(cmespeed[mask_pho & mask_cme].min()), np.log10(cmespeed[mask_pho & mask_cme].max()),
                           100)
       y_fit = polynomial(x_fit)
       a7.plot(10 ** x_fit, 10 ** y_fit, color=cmap(3), linestyle='--', alpha=0.5, linewidth=1.8,
               label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]),
                                 np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]),
                                            np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       a7.plot(10 ** x_fit, 10 ** y_fit, color=cmap(1), linestyle='--', alpha=0.6, linewidth=1.8,
               label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(flux[mask_pho & mask_cme & mask & mask_sep]),
                                 np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(flux[mask_pho & mask_cme & mask & mask_sep]),
                                            np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep]))
       polynomial = np.poly1d(coefficients)
       x_fit=np.linspace(np.log10(flux[mask_pho & mask_cme].min()), np.log10(flux[mask_pho & mask_cme].max()), 100)
       y_fit = polynomial(x_fit)
       g7.plot(10 ** x_fit, 10 ** y_fit, color=cmap(3), linestyle='--', alpha=0.5, linewidth=1.8,
               label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]),
                                 np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]),
                                            np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       g7.plot(10 ** x_fit, 10 ** y_fit, color=cmap(1), linestyle='--', alpha=0.6, linewidth=1.8,
               label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))

       coefficients = np.polyfit(np.log10(Unsigned[mask_pho & mask_cme & mask & mask_sep]),
                                 np.log10(flux[mask_pho & mask_cme & mask & mask_sep]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(Unsigned[mask_pho & mask_cme & mask & mask_sep]),
                                            np.log10(flux[mask_pho & mask_cme & mask & mask_sep]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(Unsigned[mask_pho & mask_cme].min()), np.log10(Unsigned[mask_pho & mask_cme].max()),
                           100)
       y_fit = polynomial(x_fit)
       a9.plot(10 ** x_fit, 10 ** y_fit, color=cmap(3), linestyle='--', alpha=0.5, linewidth=1.8,
               label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(Unsigned[mask_pho & mask_cme & mask & mask_sep1]),
                                 np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(Unsigned[mask_pho & mask_cme & mask & mask_sep1]),
                                            np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       a9.plot(10 ** x_fit, 10 ** y_fit, color=cmap(1), linestyle='--', alpha=0.6, linewidth=1.8,
               label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(Unsigned[mask_pho & mask_cme & mask & mask_sep]),
                                 np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(Unsigned[mask_pho & mask_cme & mask & mask_sep]),
                                            np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       g9.plot(10 ** x_fit, 10 ** y_fit, color=cmap(3), linestyle='--', alpha=0.5, linewidth=1.8,
               label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(Unsigned[mask_pho & mask_cme & mask & mask_sep1]),
                                 np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(Unsigned[mask_pho & mask_cme & mask & mask_sep1]),
                                            np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       g9.plot(10 ** x_fit, 10 ** y_fit, color=cmap(1), linestyle='--', alpha=0.6, linewidth=1.8,
               label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))

       coefficients = np.polyfit(np.log10(ratio[ mask & mask_sep]),
                                 np.log10(flux[mask_pho & mask_cme & mask & mask_sep]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(ratio[ mask & mask_sep]),
                                            np.log10(flux[mask_pho & mask_cme & mask & mask_sep]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(ratio.min()), np.log10(ratio.max()),
                           100)
       y_fit = polynomial(x_fit)
       a10.plot(10 ** x_fit, 10 ** y_fit, color=cmap(3), linestyle='--', alpha=0.5, linewidth=1.8,
               label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(ratio[ mask & mask_sep1]),
                                 np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(ratio[ mask & mask_sep1]),
                                            np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       a10.plot(10 ** x_fit, 10 ** y_fit, color=cmap(1), linestyle='--', alpha=0.6, linewidth=1.8,
               label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(ratio[ mask & mask_sep]),
                                 np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(ratio[ mask & mask_sep]),
                                            np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       g10.plot(10 ** x_fit, 10 ** y_fit, color=cmap(3), linestyle='--', alpha=0.5, linewidth=1.8,
               label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(ratio[ mask & mask_sep1]),
                                 np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(ratio[mask & mask_sep1]),
                                            np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       g10.plot(10 ** x_fit, 10 ** y_fit, color=cmap(1), linestyle='--', alpha=0.6, linewidth=1.8,
               label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))

       coefficients = np.polyfit(shear[mask_pho & mask_cme & mask & mask_sep],
                                 np.log10(flux[mask_pho & mask_cme & mask & mask_sep]), 1)
       corr_coefficient, p_value = pearsonr(shear[mask_pho & mask_cme & mask & mask_sep],
                                            np.log10(flux[mask_pho & mask_cme & mask & mask_sep]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(shear[mask_pho & mask_cme].min(), shear[mask_pho & mask_cme].max(),
                           100)
       y_fit = polynomial(x_fit)
       a11.plot( x_fit, 10 ** y_fit, color=cmap(3), linestyle='--', alpha=0.5, linewidth=1.8,
               label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(shear[mask_pho & mask_cme & mask & mask_sep1],
                                 np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]), 1)
       corr_coefficient, p_value = pearsonr(shear[mask_pho & mask_cme & mask & mask_sep1],
                                            np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       a11.plot(x_fit, 10 ** y_fit, color=cmap(1), linestyle='--', alpha=0.6, linewidth=1.8,
               label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(shear[mask_pho & mask_cme & mask & mask_sep],
                                 np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep]), 1)
       corr_coefficient, p_value = pearsonr(shear[mask_pho & mask_cme & mask & mask_sep],
                                            np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       g11.plot(x_fit, 10 ** y_fit, color=cmap(3), linestyle='--', alpha=0.5, linewidth=1.8,
               label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(shear[mask_pho & mask_cme & mask & mask_sep1],
                                 np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]), 1)
       corr_coefficient, p_value = pearsonr(shear[mask_pho & mask_cme & mask & mask_sep1],
                                            np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       g11.plot(x_fit, 10 ** y_fit, color=cmap(1), linestyle='--', alpha=0.6, linewidth=1.8,
               label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(uj_mean[mask_pho & mask_cme & mask & mask_sep]),
                                 np.log10(flux[mask_pho & mask_cme & mask & mask_sep]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(uj_mean[mask_pho & mask_cme & mask & mask_sep]),
                                            np.log10(flux[mask_pho & mask_cme & mask & mask_sep]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(uj_mean[mask_pho & mask_cme].min()), np.log10(uj_mean[mask_pho & mask_cme].max()),
                           100)
       y_fit = polynomial(x_fit)
       a12.plot(10 ** x_fit, 10 ** y_fit, color=cmap(3), linestyle='--', alpha=0.5, linewidth=1.8,
               label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(uj_mean[mask_pho & mask_cme & mask & mask_sep1]),
                                 np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(uj_mean[mask_pho & mask_cme & mask & mask_sep1]),
                                            np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       a12.plot(10 ** x_fit, 10 ** y_fit, color=cmap(1), linestyle='--', alpha=0.6, linewidth=1.8,
               label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(uj_mean[mask_pho & mask_cme & mask & mask_sep]),
                                 np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(uj_mean[mask_pho & mask_cme & mask & mask_sep]),
                                            np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       g12.plot(10 ** x_fit, 10 ** y_fit, color=cmap(3), linestyle='--', alpha=0.5, linewidth=1.8,
               label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(uj_mean[mask_pho & mask_cme & mask & mask_sep1]),
                                 np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(uj_mean[mask_pho & mask_cme & mask & mask_sep1]),
                                            np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       g12.plot(10 ** x_fit, 10 ** y_fit, color=cmap(1), linestyle='--', alpha=0.6, linewidth=1.8,
               label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))

       coefficients = np.polyfit(np.log10(uhc_mean[mask_pho & mask_cme & mask & mask_sep]),
                                 np.log10(flux[mask_pho & mask_cme & mask & mask_sep]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(uhc_mean[mask_pho & mask_cme & mask & mask_sep]),
                                            np.log10(flux[mask_pho & mask_cme & mask & mask_sep]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(uhc_mean[mask_pho & mask_cme].min()), np.log10(uhc_mean[mask_pho & mask_cme].max()),
                           100)
       y_fit = polynomial(x_fit)
       a13.plot(10 ** x_fit, 10 ** y_fit, color=cmap(3), linestyle='--', alpha=0.5, linewidth=1.8,
               label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(uhc_mean[mask_pho & mask_cme & mask & mask_sep1]),
                                 np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(uhc_mean[mask_pho & mask_cme & mask & mask_sep1]),
                                            np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       a13.plot(10 ** x_fit, 10 ** y_fit, color=cmap(1), linestyle='--', alpha=0.6, linewidth=1.8,
               label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(uhc_mean[mask_pho & mask_cme & mask & mask_sep]),
                                 np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(uhc_mean[mask_pho & mask_cme & mask & mask_sep]),
                                            np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       g13.plot(10 ** x_fit, 10 ** y_fit, color=cmap(3), linestyle='--', alpha=0.5, linewidth=1.8,
               label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(uhc_mean[mask_pho & mask_cme & mask & mask_sep1]),
                                 np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(uhc_mean[mask_pho & mask_cme & mask & mask_sep1]),
                                            np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       g13.plot(10 ** x_fit, 10 ** y_fit, color=cmap(1), linestyle='--', alpha=0.6, linewidth=1.8,
               label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))

       coefficients = np.polyfit(np.log10(hc_total[mask_pho & mask_cme & mask & mask_sep]),
                                 np.log10(flux[mask_pho & mask_cme & mask & mask_sep]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(hc_total[mask_pho & mask_cme & mask & mask_sep]),
                                            np.log10(flux[mask_pho & mask_cme & mask & mask_sep]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(hc_total[mask_pho & mask_cme].min()), np.log10(hc_total[mask_pho & mask_cme].max()),
                           100)
       y_fit = polynomial(x_fit)
       a14.plot(10 ** x_fit, 10 ** y_fit, color=cmap(3), linestyle='--', alpha=0.5, linewidth=1.8,
               label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(hc_total[mask_pho & mask_cme & mask & mask_sep1]),
                                 np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(hc_total[mask_pho & mask_cme & mask & mask_sep1]),
                                            np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       a14.plot(10 ** x_fit, 10 ** y_fit, color=cmap(1), linestyle='--', alpha=0.6, linewidth=1.8,
               label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(hc_total[mask_pho & mask_cme & mask & mask_sep]),
                                 np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(hc_total[mask_pho & mask_cme & mask & mask_sep]),
                                            np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       g14.plot(10 ** x_fit, 10 ** y_fit, color=cmap(3), linestyle='--', alpha=0.5, linewidth=1.8,
               label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(hc_total[mask_pho & mask_cme & mask & mask_sep1]),
                                 np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(hc_total[mask_pho & mask_cme & mask & mask_sep1]),
                                            np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       g14.plot(10 ** x_fit, 10 ** y_fit, color=cmap(1), linestyle='--', alpha=0.6, linewidth=1.8,
               label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))

       coefficients = np.polyfit(np.log10(gbh_mean[mask_pho & mask_cme & mask & mask_sep]),
                                 np.log10(flux[mask_pho & mask_cme & mask & mask_sep]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(gbh_mean[mask_pho & mask_cme & mask & mask_sep]),
                                            np.log10(flux[mask_pho & mask_cme & mask & mask_sep]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(gbh_mean[mask_pho & mask_cme].min()), np.log10(gbh_mean[mask_pho & mask_cme].max()),
                           100)
       y_fit = polynomial(x_fit)
       a15.plot(10 ** x_fit, 10 ** y_fit, color=cmap(3), linestyle='--', alpha=0.5, linewidth=1.8,
               label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(gbh_mean[mask_pho & mask_cme & mask & mask_sep1]),
                                 np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(gbh_mean[mask_pho & mask_cme & mask & mask_sep1]),
                                            np.log10(flux[mask_pho & mask_cme & mask & mask_sep1]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       a15.plot(10 ** x_fit, 10 ** y_fit, color=cmap(1), linestyle='--', alpha=0.6, linewidth=1.8,
               label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(gbh_mean[mask_pho & mask_cme & mask & mask_sep]),
                                 np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(gbh_mean[mask_pho & mask_cme & mask & mask_sep]),
                                            np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       g15.plot(10 ** x_fit, 10 ** y_fit, color=cmap(3), linestyle='--', alpha=0.5, linewidth=1.8,
               label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient))
       coefficients = np.polyfit(np.log10(gbh_mean[mask_pho & mask_cme & mask & mask_sep1]),
                                 np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]), 1)
       corr_coefficient, p_value = pearsonr(np.log10(gbh_mean[mask_pho & mask_cme & mask & mask_sep1]),
                                            np.log10(cmespeed[mask_pho & mask_cme & mask & mask_sep1]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       g15.plot(10 ** x_fit, 10 ** y_fit, color=cmap(1), linestyle='--', alpha=0.6, linewidth=1.8,
               label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))'''




'''g1.set_xlabel('E_total (erg)')
g1.set_ylim(0,1)
g1.legend(fontsize=7)

g2.set_xlabel('J_total (A)')
g2.set_ylim(0,1)

g3.set_ylim(0,1)
g3.set_xlabel('Flux HED (Mx)')


g4.set_ylim(0,1)
g4.set_xlabel('Area HED (cm^-2)')

g5.set_ylim(0,1)
g5.set_xlabel('ALp_mean (Mm^-1)')

g6.set_ylim(0,1)
g6.set_xlabel('Lpil (Mm)')

g7.set_ylim(0,1)
g7.set_xlabel('CME speed (km/s)')

g8.set_ylim(0,1)
g8.set_xlabel('Flux (W/m^2)')

g9.set_ylim(0,1)
g9.set_xlabel('Unsigned AR Flux (Mx)')

g10.set_ylim(0,1)
g10.set_xlabel('ALp/Unsigned (Mm^-1 Mx^-1)')

g11.set_ylim(0,1)
g11.set_xlabel('shear angle (Deg)')

g12.set_ylim(0,1)
g12.set_xlabel('uj_mean (mA m^-2)')

g13.set_ylim(0,1)
g13.set_xlabel('uhc_mean (G^2 m^-1)')

g14.set_ylim(0,1)
g14.set_xlabel('hc_total (G^2 m^-1)')

g15.set_ylim(0,1)
g15.set_xlabel('GBH_mean (G m^-1)')

a1.set_xlabel('E_total (erg)')
a1.set_ylim(0,1)
a1.legend(fontsize=7)

a2.set_xlabel('J_total (A)')
a2.set_ylim(0,1)

a3.set_ylim(0,1)
a3.set_xlabel('Flux HED (Mx)')


a4.set_ylim(0,1)
a4.set_xlabel('Area HED (Mx)')

a5.set_ylim(0,1)
a5.set_xlabel('ALp_mean (Mm^-1)')

a6.set_ylim(0,1)
a6.set_xlabel('Lpil (Mm)')

a7.set_ylim(0,1)
a7.set_xlabel('CME speed (km/s)')

a8.set_ylim(0,1)
a8.set_xlabel('Flux (W/m^2)')

a9.set_ylim(0,1)
a9.set_xlabel('Unsigned AR Flux (Mx)')

a10.set_ylim(0,1)
a10.set_xlabel('ALp/Unsigned (Mm^-1 Mx^-1)')

a11.set_ylim(0,1)
a11.set_xlabel('shear angle (Deg)')

a12.set_ylim(0,1)
a12.set_xlabel('uj_mean (mA m^-2)')

a13.set_ylim(0,1)
a13.set_xlabel('uhc_mean (G^2 m^-1)')

a14.set_ylim(0,1)
a14.set_xlabel('hc_total (G^2 m^-1)')

a15.set_ylim(0,1)
a15.set_xlabel('GBH_mean (G m^-1)')'''



a1.set_xlabel('log-E_total (erg)')
a1.set_yscale('log')
a1.set_xscale('log')
a1.legend(fontsize=7)


a2.set_xlabel('log-j_total (A)log')
a2.set_yscale('log')
a2.set_xscale('log')
a2.legend(fontsize=7)

a3.set_xlabel('log-Flux_HED (Mx)')
a3.set_yscale('log')
a3.set_xscale('log')
a3.legend(fontsize=7)

a4.set_xlabel('log-Area_HED (cm^-2)')
a4.set_yscale('log')
a4.set_xscale('log')
a4.legend(fontsize=7)
a5.set_xlabel('Alp_mean (Mm^-1)')
a5.set_yscale('log')
a5.set_xscale('log')
a5.legend(fontsize=7)


a6.set_xlabel('LPIL (Mm)')
a6.set_yscale('log')
a6.legend(fontsize=7)


a7.set_xlabel('CME speed (km/s)')
a7.set_yscale('log')
a7.set_xscale('log')
a7.legend(fontsize=7)

a8.set_xlabel('SXR flux (W/m^2)')
a8.set_yscale('log')
a8.set_xscale('log')
a8.legend(fontsize=7)

a9.set_xlabel('Unsigned AR Flux (Mx)')
a9.set_yscale('log')
a9.set_xscale('log')
a9.legend(fontsize=7)

a10.set_xlabel('ALp/Unsigned (Mm^-1 Mx^-1)')
a10.set_yscale('log')
a10.set_xscale('log')
a10.legend(fontsize=7)

a11.set_xlabel('shear angle (Deg)')
a11.set_yscale('log')
a11.legend(fontsize=7)

a12.set_xlabel('uj_mean (mA m^-2)')
a12.set_yscale('log')
a12.set_xscale('log')

a12.set_xticks([10**(-2.2),10**(-2.0),10**(-1.8)])
a12.set_xticklabels(['$10^{-2.2}$','$10^{-2.0}$', '$10^{-1.8}$'])
a12.legend(fontsize=7)

a13.set_xlabel('uhc_mean (G^2 m^-1)')
a13.set_yscale('log')
a13.set_xscale('log')
a13.legend(fontsize=7)

a14.set_xlabel('hc_total (G^2 m^-1)')
a14.set_yscale('log')
a14.set_xscale('log')
a14.legend(fontsize=7)

a15.set_xlabel('GBH_mean (G m^-1)')
a15.set_yscale('log')
a15.set_xscale('log')
a15.set_xticks([10**(-4.2),10**(-4.0),10**(-3.8)])
a15.set_xticklabels(['$10^{-4.2}$','$10^{-4.0}$', '$10^{-3.8}$'])
a15.legend(fontsize=7)







b1.set_xlabel('log-E_total (erg)')
b1.set_ylim(0,1)
b1.legend(fontsize=7)

b2.set_xlabel('log-J_total (A)')
b2.set_ylim(0,1)

b3.set_ylim(0,1)
b3.set_xlabel('log-Flux HED (Mx)')


b4.set_ylim(0,1)
b4.set_xlabel('log-Area HED (cm^-2)')

b5.set_ylim(0,1)
b5.set_xlabel('ALp_mean (Mm^-1)')

b6.set_ylim(0,1)
b6.set_xlabel('Lpil (Mm)')

b7.set_ylim(0,1)
b7.set_xlabel('log-CME speed (km/s)')

b8.set_ylim(0,1)
b8.set_xlabel('log-SXR Flux (W/m^2)')

b9.set_ylim(0,1)
b9.set_xlabel('log-Unsigned AR Flux (Mx)')

b10.set_ylim(0,1)
b10.set_xlabel('ALp/Unsigned (Mm^-1 Mx^-1)')

b11.set_ylim(0,1)
b11.set_xlabel('shear angle (Deg)')

b12.set_ylim(0,1)
b12.set_xlabel('log-uj_mean (mA m^-2)')

b13.set_ylim(0,1)
b13.set_xlabel('log-uhc_mean (G^2 m^-1)')

b14.set_ylim(0,1)
b14.set_xlabel('log-hc_total (G^2 m^-1)')

b15.set_ylim(0,1)
b15.set_xlabel('log-GBH_mean (G m^-1)')


g1.set_xlabel('E_total (erg)')
g1.set_xscale('log')
g1.legend(fontsize=7)

g2.set_xlabel('j_total (A)')

g2.set_xscale('log')



g3.set_xlabel('Flux_HED (Mx)')

g3.set_xscale('log')



g4.set_xlabel('Area_HED (cm^-2)')

g4.set_xscale('log')



g5.set_xlabel('Alp_mean (Mm^-1)')

g5.set_xscale('log')



g6.set_xlabel('LPIL (Mm)')



g7.set_xlabel('Flux (W/m^2)')

g7.set_xscale('log')

g8.set_xlabel('CME speed (km/s)')





g9.set_xlabel('Unsigned AR Flux (Mx)')

g9.set_xscale('log')



g10.set_xlabel('ALp/Unsigned (Mm^-1 Mx^-1)')

g10.set_xscale('log')



g11.set_xlabel('shear angle (Deg)')




g12.set_xlabel('uj_mean (mA m^-2)')

g12.set_xscale('log')
g12.set_xticks([10**(-2.2),10**(-2.0),10**(-1.8)])
g12.set_xticklabels(['$10^{-2.2}$','$10^{-2.0}$', '$10^{-1.8}$'])



g13.set_xlabel('uhc_mean (G^2 m^-1)')

g13.set_xscale('log')



g14.set_xlabel('hc_total (G^2 m^-1)')

g14.set_xscale('log')



g15.set_xlabel('GBH_mean (G m^-1)')

g15.set_xscale('log')
g15.set_xticks([10**(-4.2),10**(-4.0),10**(-3.8)])
g15.set_xticklabels(['$10^{-4.2}$','$10^{-4.0}$', '$10^{-3.8}$'])




plt.show()