import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import pearsonr
import matplotlib as mpl
cmap = mpl.cm.get_cmap("viridis", 10)
smap = mpl.cm.get_cmap("spring",10)
amap=mpl.cm.get_cmap("RdBu",10)
tmap=mpl.cm.get_cmap("terrain",10)
# 读取Excel文件

df1 = pd.read_excel('/Users/duan/Desktop/Finalfig/SolarErupDB_Kazachenko2023_V3_back.xlsx')

# 定义速度的范围和标签
bins = [0, 359, float('inf')]
labels = [1, 2]

# 使用 pd.cut() 进行分类
width = df1['width(deg)']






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

mask_pho =  ~np.isnan(E_total)
mask_cme =  ~np.isnan(cmespeed)
mask_sep = sep !=1
mask_sep1 = sep == 1


widthtype = pd.cut(width[mask_cme], bins=bins, labels=labels, right=False)


fig3= plt.figure(figsize=(15,15))
axx1 = fig3.add_subplot(4,3,1)
axx2 = fig3.add_subplot(4,3,2)
axx3 = fig3.add_subplot(4,3,3)
axx4 = fig3.add_subplot(4,3,4)
axx5 = fig3.add_subplot(4,3,5)
axx6 = fig3.add_subplot(4,3,6)
axx7 = fig3.add_subplot(4,3,7)
axx8 = fig3.add_subplot(4,3,8)
axx9 = fig3.add_subplot(4,3,9)
axx10 = fig3.add_subplot(4,3,10)
axx11 = fig3.add_subplot(4,3,11)


fig= plt.figure(figsize=(15,15))
ax1 = fig.add_subplot(4,3,1)
ax2 = fig.add_subplot(4,3,2)
ax3 = fig.add_subplot(4,3,3)
ax4 = fig.add_subplot(4,3,4)
ax5 = fig.add_subplot(4,3,5)
ax6 = fig.add_subplot(4,3,6)
ax7 = fig.add_subplot(4,3,7)
ax8 = fig.add_subplot(4,3,8)
ax9 = fig.add_subplot(4,3,9)
ax10 = fig.add_subplot(4,3,10)
ax11 = fig.add_subplot(4,3,11)

for type in widthtype.unique():
    mask = widthtype == type
    if type ==1:
       ax1.scatter(E_total[mask_pho&mask],cmespeed[mask_pho&mask],color=cmap(5),marker='o',facecolor='none',s=30,label='None Halo')
       ax1.scatter(E_total[mask & mask_sep1], cmespeed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       coefficients = np.polyfit(np.log10(E_total[mask_pho&mask]), np.log10(cmespeed[mask_pho&mask]), 1)
       corr_coefficient_none,p_value_none=pearsonr(np.log10(E_total[mask_pho&mask]),np.log10(cmespeed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(E_total[mask_pho].min()), np.log10(E_total[mask_pho].max()), 100)
       y_fit = polynomial(x_fit)
       ax1.plot(10**x_fit, 10**y_fit, color=smap(1), linestyle='solid',alpha=1,linewidth=0.5,label='r={:.2f}-None Halo'.format(corr_coefficient_none))
       num_bins = 10
       bin_width = (np.log10(E_total[mask_pho].max()) - np.log10(E_total[mask_pho].min())) / num_bins
       bins0 = np.arange(np.log10(E_total[mask_pho].min()), np.log10(E_total[mask_pho].max()) + bin_width, bin_width)
       hist, bin_edges = np.histogram(np.log10(E_total[mask_pho & mask]), bins=bins0)
       axx1.bar(bin_edges[:-1], hist / 86, width=bin_width, align='edge', color=cmap(5), alpha=0.4,
                label='None Halo N=87')
       axx1.plot(np.linspace(0, 100) * 0 + np.log10(E_total[mask_pho & mask].mean()), np.linspace(0, 100), color=cmap(5),
                 linestyle='--', label='Mean value={:.2g}'.format(E_total[mask_pho & mask].mean()))
    elif type ==2:
        ax1.scatter(E_total[mask_pho&mask], cmespeed[mask_pho&mask],color=cmap(5), marker='^',s=30,
                    label='Halo')
        ax1.scatter(E_total[mask & mask_sep1],cmespeed[mask & mask_sep1],color=cmap(1),marker='^',s=30,label='SEP')
        coefficients = np.polyfit(np.log10(E_total[mask_pho&mask]), np.log10(cmespeed[mask_pho&mask]), 1)
        corr_coefficient_halo, p_value_halo = pearsonr(np.log10(E_total[mask_pho&mask]), np.log10(cmespeed[mask_pho&mask]))
        polynomial = np.poly1d(coefficients)
        y_fit = polynomial(x_fit)
        ax1.plot(10**x_fit, 10 ** y_fit, color=smap(5), linestyle='solid', alpha=1, linewidth=0.5,
                 label='r={:.2f}-Halo'.format(corr_coefficient_halo))
        hist, bin_edges = np.histogram(np.log10(E_total[mask_pho & mask]), bins=bins0)
        axx1.bar(bin_edges[:-1], hist / 51, width=bin_width, align='edge', color=cmap(3), alpha=0.4,
                 label=' Halo N=51')
        axx1.plot(np.linspace(0, 100) * 0 + np.log10(E_total[mask_pho & mask].mean()), np.linspace(0, 100),
                  color=cmap(3),linestyle='--', label='Mean value={:.2g}'.format(E_total[mask_pho & mask].mean()))
axx1.set_ylim(0,1)
axx1.set_ylabel('Count Rate')
axx1.set_xlabel('E_TOTAL[erg cm^-1] ')
axx1.set_xticks([21,22,23,24])
axx1.set_xticklabels(['$10^{21}$','$10^{22}$','$10^{23}$','$10^{24}$'])
axx1.legend(fontsize=8)
'''for type in widthtype.unique():
    mask = widthtype == type
    if type ==1:
       ax2.scatter(T[mask_cme&mask],cmespeed[mask_cme&mask],color=cmap(5),marker='o',facecolor='none',s=30)
       ax2.scatter(T[mask & mask_sep1], cmespeed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       coefficients3 = np.polyfit(T[mask_cme & mask], np.log10(cmespeed[mask_cme & mask]), 1)
       corr_coefficient_none,p_value_none=pearsonr(T[mask_cme&mask],np.log10(cmespeed[mask_cme&mask]))
       polynomial3 = np.poly1d(coefficients3)
       x_fit = np.linspace(T[mask_cme].min(), T[mask_cme].max(), 100)
       y_fit = polynomial3(x_fit)
       ax2.plot(x_fit, 10**y_fit, color=smap(1), linestyle='solid',alpha=1,linewidth=0.5,label='r={:.2f}-None Halo'.format(corr_coefficient_none))
    elif type ==2:
        ax2.scatter(T[mask_cme & mask], cmespeed[mask_cme & mask], color=cmap(5), marker='^',s=30)
        ax2.scatter(T[mask&mask_sep1],cmespeed[mask&mask_sep1],color=cmap(1),marker='^',s=30)
        coefficients4 = np.polyfit(T[mask_cme & mask], np.log10(cmespeed[mask_cme & mask]), 1)
        corr_coefficient_halo, p_value_halo = pearsonr(T[mask_cme & mask], np.log10(cmespeed[mask_cme & mask]))
        polynomial4 = np.poly1d(coefficients4)
        y_fit = polynomial4(x_fit)
        ax2.plot(x_fit, 10 ** y_fit, color=smap(5), linestyle='solid', alpha=1, linewidth=0.5,
                 label='r={:.2f}-Halo'.format(corr_coefficient_halo))
'''

for type in widthtype.unique():
    mask = widthtype == type
    if type ==1:
       ax2.scatter(area_hed[mask_pho&mask],cmespeed[mask_pho&mask],color=cmap(5),marker='o',facecolor='none',s=30)
       ax2.scatter(area_hed[mask & mask_sep1], cmespeed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       coefficients = np.polyfit(np.log10(area_hed[mask_pho&mask]), np.log10(cmespeed[mask_pho & mask]), 1)
       corr_coefficient_none,p_value_none=pearsonr(np.log10(area_hed[mask_pho&mask]),np.log10(cmespeed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(area_hed[mask_pho].min()), np.log10(area_hed[mask_pho].max()), 100)
       y_fit = polynomial(x_fit)
       ax2.plot(10**x_fit, 10**y_fit, color=smap(1), linestyle='solid',alpha=1,linewidth=0.5,label='r={:.2f}-None Halo'.format(corr_coefficient_none))
       num_bins = 10
       bin_width = (np.log10(area_hed[mask_pho].max()) - np.log10(area_hed[mask_pho].min())) / num_bins
       bins0 = np.arange(np.log10(area_hed[mask_pho].min()), np.log10(area_hed[mask_pho].max()) + bin_width, bin_width)
       hist, bin_edges = np.histogram(np.log10(area_hed[mask_pho & mask]), bins=bins0)
       axx2.bar(bin_edges[:-1], hist / 86, width=bin_width, align='edge', color=cmap(5), alpha=0.4)
       axx2.plot(np.linspace(0, 100) * 0 + np.log10(area_hed[mask_pho & mask].mean()), np.linspace(0, 100),
                 color=cmap(5),
                 linestyle='--', label='Mean value={:.2g}'.format(area_hed[mask_pho & mask].mean()))
    elif type ==2:
        ax2.scatter(area_hed[mask_pho&mask], cmespeed[mask_pho&mask], color=cmap(5), marker='^',s=30)
        ax2.scatter(area_hed[mask&mask_sep1],cmespeed[mask&mask_sep1],color=cmap(1),marker='^',s=30)
        coefficients = np.polyfit(np.log10(area_hed[mask_pho&mask]), np.log10(cmespeed[mask_pho&mask]), 1)
        corr_coefficient_halo, p_value_halo = pearsonr(np.log10(area_hed[mask_pho&mask]), np.log10(cmespeed[mask_pho&mask]))
        polynomial = np.poly1d(coefficients)
        y_fit = polynomial(x_fit)
        ax2.plot(10**x_fit, 10 ** y_fit, color=smap(5), linestyle='solid', alpha=1, linewidth=0.5,
                 label='r={:.2f}-Halo'.format(corr_coefficient_halo))
        hist, bin_edges = np.histogram(np.log10(area_hed[mask_pho & mask]), bins=bins0)
        axx2.bar(bin_edges[:-1], hist / 51, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
        axx2.plot(np.linspace(0, 100) * 0 + np.log10(area_hed[mask_pho & mask].mean()), np.linspace(0, 100),
                  color=cmap(3),
                  linestyle='--', label='Mean value={:.2g}'.format(area_hed[mask_pho & mask].mean()))
axx2.set_ylim(0,1)
axx2.set_ylabel('Count Rate')
axx2.set_xlabel('AREA_HED[CM^2]')
axx2.set_xticks([16,17,18,19])
axx2.set_xticklabels(['$10^{16}$','$10^{17}$','$10^{18}$','$10^{19}$'])
axx2.legend(fontsize=8)
for type in widthtype.unique():
    mask = widthtype == type
    if type ==1:
       ax3.scatter(flux_hed[mask_pho&mask],cmespeed[mask_pho&mask],color=cmap(5),marker='o',facecolor='none',s=30)
       ax3.scatter(flux_hed[mask & mask_sep1], cmespeed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       coefficients = np.polyfit(np.log10(flux_hed[mask_pho&mask]), np.log10(cmespeed[mask_pho&mask]), 1)
       corr_coefficient_none,p_value_none=pearsonr(np.log10(flux_hed[mask_pho&mask]),np.log10(cmespeed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(flux_hed[mask_pho].min()), np.log10(flux_hed[mask_pho].max()), 100)
       y_fit = polynomial(x_fit)
       ax3.plot(10**x_fit, 10**y_fit, color=smap(1), linestyle='solid',alpha=1,linewidth=0.5,label='r={:.2f}-None Halo'.format(corr_coefficient_none))
       num_bins = 10
       bin_width = (np.log10(flux_hed[mask_pho].max()) - np.log10(flux_hed[mask_pho].min())) / num_bins
       bins0 = np.arange(np.log10(flux_hed[mask_pho].min()), np.log10(flux_hed[mask_pho].max()) + bin_width, bin_width)
       hist, bin_edges = np.histogram(np.log10(flux_hed[mask_pho & mask]), bins=bins0)
       axx3.bar(bin_edges[:-1], hist / 86, width=bin_width, align='edge', color=cmap(5), alpha=0.4)
       axx3.plot(np.linspace(0, 100) * 0 + np.log10(flux_hed[mask_pho & mask].mean()), np.linspace(0, 100),
                 color=cmap(5),
                 linestyle='--', label='Mean value={:.2g}'.format(flux_hed[mask_pho & mask].mean()))
    elif type ==2:
       ax3.scatter(flux_hed[mask_pho&mask], cmespeed[mask_pho&mask], color=cmap(5), marker='^',s=30)
       ax3.scatter(flux_hed[mask&mask_sep1],cmespeed[mask&mask_sep1],color=cmap(1),marker='^',s=30)
       coefficients = np.polyfit(np.log10(flux_hed[mask_pho&mask]), np.log10(cmespeed[mask_pho&mask]), 1)
       corr_coefficient_halo, p_value_halo = pearsonr(np.log10(flux_hed[mask_pho&mask]), np.log10(cmespeed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       ax3.plot(10**x_fit, 10 ** y_fit, color=smap(5), linestyle='solid', alpha=1, linewidth=0.5,
                 label='r={:.2f}-Halo'.format(corr_coefficient_halo))
       hist, bin_edges = np.histogram(np.log10(flux_hed[mask_pho & mask]), bins=bins0)
       axx3.bar(bin_edges[:-1], hist / 51, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       axx3.plot(np.linspace(0, 100) * 0 + np.log10(flux_hed[mask_pho & mask].mean()), np.linspace(0, 100),
                 color=cmap(3),linestyle='--', label='Mean value={:.2g}'.format(flux_hed[mask_pho & mask].mean()))
axx3.set_ylim(0,1)
axx3.set_ylabel('Count Rate')
axx3.set_xlabel('Flux_HED [Mx]')
axx3.set_xticks([18,19,20,21,22])
axx3.set_xticklabels(['$10^{18}$','$10^{19}$','$10^{20}$','$10^{21}$','$10^{22}$'])
axx3.legend(fontsize=8)
for type in widthtype.unique():
    mask = widthtype == type
    if type ==1:
       ax4.scatter(shear[mask_pho&mask],cmespeed[mask_pho&mask],color=cmap(5),marker='o',facecolor='none',s=30)
       ax4.scatter(shear[mask&mask_sep1], cmespeed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       coefficients = np.polyfit(shear[mask_pho&mask], np.log10(cmespeed[mask_pho&mask]), 1)
       corr_coefficient_none,p_value_none=pearsonr(shear[mask_pho&mask],np.log10(cmespeed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(shear[mask_pho].min(), shear[mask_pho].max(), 100)
       y_fit = polynomial(x_fit)
       ax4.plot(x_fit, 10**y_fit, color=smap(1), linestyle='solid',alpha=1,linewidth=0.5,label='r={:.2f}-None Halo'.format(corr_coefficient_none))
       num_bins = 10
       bin_width = (shear[mask_pho].max() - shear[mask_pho].min()) / num_bins
       bins0 = np.arange(shear[mask_pho].min(), shear[mask_pho].max() + bin_width, bin_width)
       hist, bin_edges = np.histogram(shear[mask_pho & mask], bins=bins0)
       axx4.bar(bin_edges[:-1], hist / 86, width=bin_width, align='edge', color=cmap(5), alpha=0.4)
       axx4.plot(np.linspace(0, 100) * 0 + shear[mask_pho & mask].mean(), np.linspace(0, 100),
                 color=cmap(5),
                 linestyle='--', label='Mean value={:.2g}'.format(shear[mask_pho & mask].mean()))
    elif type ==2:
       ax4.scatter(shear[mask_pho&mask],cmespeed[mask_pho&mask], color=cmap(5), marker='^',s=30)
       ax4.scatter(shear[mask&mask_sep1],cmespeed[mask&mask_sep1],color=cmap(1),marker='^',s=30)
       coefficients = np.polyfit(shear[mask_pho&mask], np.log10(cmespeed[mask_pho&mask]), 1)
       corr_coefficient_halo, p_value_halo = pearsonr(shear[mask_pho&mask], np.log10(cmespeed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       ax4.plot(x_fit, 10 ** y_fit, color=smap(1), linestyle='--', alpha=1, linewidth=2,
                 label='r={:.2f}-Halo'.format(corr_coefficient_halo))
       hist, bin_edges = np.histogram(shear[mask_pho & mask], bins=bins0)
       axx4.bar(bin_edges[:-1], hist / 51, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       axx4.plot(np.linspace(0, 100) * 0 + shear[mask_pho & mask].mean(), np.linspace(0, 100),
                 color=cmap(3),
                 linestyle='--', label='Mean value={:.2g}'.format(shear[mask_pho & mask].mean()))
axx4.set_ylim(0,1)
axx4.set_ylabel('Count Rate')
axx4.set_xlabel('Shear Angle [Deg]')
axx4.legend(fontsize=8)

for type in widthtype.unique():
    mask = widthtype == type
    if type ==1:
       ax5.scatter(uj_mean[mask_pho&mask],cmespeed[mask_pho&mask],color=cmap(5),marker='o',facecolor='none',s=30)
       ax5.scatter(uj_mean[mask&mask_sep1], cmespeed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       coefficients = np.polyfit(np.log10(uj_mean[mask_pho&mask]), np.log10(cmespeed[mask_pho&mask]), 1)
       corr_coefficient_none,p_value_none=pearsonr(np.log10(uj_mean[mask_pho&mask]),np.log10(cmespeed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(uj_mean[mask_pho].min()), np.log10(uj_mean[mask_pho].max()), 100)
       y_fit = polynomial(x_fit)
       ax5.plot(10**x_fit, 10**y_fit, color=smap(1), linestyle='solid',alpha=1,linewidth=0.5,label='r={:.2f}-None Halo'.format(corr_coefficient_none))
       num_bins = 10
       bin_width = (np.log10(uj_mean[mask_pho].max()) - np.log10(uj_mean[mask_pho].min())) / num_bins
       bins0 = np.arange(np.log10(uj_mean[mask_pho].min()), np.log10(uj_mean[mask_pho].max()) + bin_width, bin_width)
       hist, bin_edges = np.histogram(np.log10(uj_mean[mask_pho & mask]), bins=bins0)
       axx5.bar(bin_edges[:-1], hist / 86, width=bin_width, align='edge', color=cmap(5), alpha=0.4)
       axx5.plot(np.linspace(0, 100) * 0 + np.log10(uj_mean[mask_pho & mask].mean()), np.linspace(0, 100),
                 color=cmap(5),
                 linestyle='--', label='Mean value={:.2g}'.format(uj_mean[mask_pho & mask].mean()))
    elif type ==2:
       ax5.scatter(uj_mean[mask_pho&mask],cmespeed[mask_pho&mask], color=cmap(5), marker='^',s=30)
       ax5.scatter(uj_mean[mask&mask_sep1],cmespeed[mask&mask_sep1],color=cmap(1),marker='^',s=30)
       coefficients = np.polyfit(np.log10(uj_mean[mask_pho&mask]), np.log10(cmespeed[mask_pho&mask]), 1)
       corr_coefficient_halo, p_value_halo = pearsonr(np.log10(uj_mean[mask_pho&mask]), np.log10(cmespeed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       ax5.plot(10**x_fit, 10 ** y_fit, color=smap(1), linestyle='--', alpha=1, linewidth=2,
                 label='r={:.2f}-Halo'.format(corr_coefficient_halo))
       hist, bin_edges = np.histogram(np.log10(uj_mean[mask_pho & mask]), bins=bins0)
       axx5.bar(bin_edges[:-1], hist / 51, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       axx5.plot(np.linspace(0, 100) * 0 + np.log10(uj_mean[mask_pho & mask].mean()), np.linspace(0, 100),
                 color=cmap(3),
                 linestyle='--', label='Mean value={:.2g}'.format(uj_mean[mask_pho & mask].mean()))
axx5.set_ylim(0,1)
axx5.set_ylabel('Count Rate')
axx5.set_xlabel('UJ_MEAN[mA m^-2]')
axx5.set_xticks([-2.1,-2.0,-1.9])
axx5.set_xticklabels(['$10^{-2.1}$','$10^{-2.0}$','$10^{-1.9}$'])
axx5.legend(fontsize=8)

for type in widthtype.unique():
    mask = widthtype == type
    if type ==1:
       ax6.scatter(j_t[mask_pho&mask],cmespeed[mask_pho&mask],color=cmap(5),marker='o',facecolor='none',s=30)
       ax6.scatter(j_t[mask&mask_sep1], cmespeed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       coefficients = np.polyfit(np.log10(j_t[mask_pho&mask]), np.log10(cmespeed[mask_pho&mask]), 1)
       corr_coefficient_none,p_value_none=pearsonr(np.log10(j_t[mask_pho&mask]),np.log10(cmespeed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(j_t[mask_pho].min()), np.log10(j_t[mask_pho].max()), 100)
       y_fit = polynomial(x_fit)
       ax6.plot(10**x_fit, 10**y_fit, color=smap(1), linestyle='solid',alpha=1,linewidth=0.5,label='r={:.2f}-None Halo'.format(corr_coefficient_none))
       num_bins = 10
       bin_width = (np.log10(j_t[mask_pho].max()) - np.log10(j_t[mask_pho].min())) / num_bins
       bins0 = np.arange(np.log10(j_t[mask_pho].min()), np.log10(j_t[mask_pho].max()) + bin_width, bin_width)
       hist, bin_edges = np.histogram(np.log10(j_t[mask_pho & mask]), bins=bins0)
       axx6.bar(bin_edges[:-1], hist / 86, width=bin_width, align='edge', color=cmap(5), alpha=0.4)
       axx6.plot(np.linspace(0, 100) * 0 + np.log10(j_t[mask_pho & mask].mean()), np.linspace(0, 100),
                 color=cmap(5),
                 linestyle='--', label='Mean value={:.2g}'.format(j_t[mask_pho & mask].mean()))
    elif type ==2:
       ax6.scatter(j_t[mask_pho&mask],cmespeed[mask_pho&mask], color=cmap(5), marker='^',s=30)
       ax6.scatter(j_t[mask&mask_sep1],cmespeed[mask&mask_sep1],color=cmap(1),marker='^',s=30)
       coefficients = np.polyfit(np.log10(j_t[mask_pho&mask]), np.log10(cmespeed[mask_pho & mask]), 1)
       corr_coefficient_halo, p_value_halo = pearsonr(np.log10(j_t[mask_pho&mask]), np.log10(cmespeed[mask_pho & mask]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       ax6.plot(10**x_fit, 10 ** y_fit, color=smap(1), linestyle='--', alpha=1, linewidth=2,
                 label='r={:.2f}-Halo'.format(corr_coefficient_halo))
       hist, bin_edges = np.histogram(np.log10(j_t[mask_pho & mask]), bins=bins0)
       axx6.bar(bin_edges[:-1], hist / 51, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       axx6.plot(np.linspace(0, 100) * 0 + np.log10(j_t[mask_pho & mask].mean()), np.linspace(0, 100),
                 color=cmap(3),
                 linestyle='--', label='Mean value={:.2g}'.format(j_t[mask_pho & mask].mean()))
axx6.set_ylim(0,1)
axx6.set_ylabel('Count Rate')
axx6.set_xlabel('J_TOTAL[A]')
axx6.set_xticks([10,11,12,13,14])
axx6.set_xticklabels(['$10^{10}$','$10^{11}$','$10^{12}$','$10^{13}$','$10^{14}$'])
axx6.legend(fontsize=8)

'''for type in widthtype.unique():
    mask = widthtype == type
    if type ==1:
       ax8.scatter(ARarea[mask_cme&mask],cmespeed[mask_cme&mask],color=cmap(5),marker='o',facecolor='none',s=30)
       ax8.scatter(ARarea[mask&mask_sep1], cmespeed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       coefficients = np.polyfit(np.log10(ARarea[mask_cme&mask]), np.log10(cmespeed[mask_cme & mask]), 1)
       corr_coefficient_none,p_value_none=pearsonr(np.log10(ARarea[mask_cme&mask]),np.log10(cmespeed[mask_cme&mask]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(ARarea[mask_cme].min()), np.log10(ARarea[mask_cme].max()), 100)
       y_fit = polynomial(x_fit)
       ax8.plot(10**x_fit, 10**y_fit, color=smap(1), linestyle='solid',alpha=1,linewidth=0.5,label='r={:.2f}-None Halo'.format(corr_coefficient_none))
    elif type ==2:
       ax8.scatter(ARarea[mask_cme&mask],cmespeed[mask_cme&mask], color=cmap(5), marker='^',s=30)
       ax8.scatter(ARarea[mask&mask_sep1],cmespeed[mask&mask_sep1],color=cmap(1),marker='^',s=30)
       coefficients = np.polyfit(np.log10(ARarea[mask_cme&mask]), np.log10(cmespeed[mask_cme & mask]), 1)
       corr_coefficient_halo, p_value_halo = pearsonr(np.log10(ARarea[mask_cme&mask]), np.log10(cmespeed[mask_cme & mask]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       ax8.plot(10**x_fit, 10 ** y_fit, color=smap(5), linestyle='solid', alpha=1, linewidth=0.5,
                 label='r={:.2f}-Halo'.format(corr_coefficient_halo))'''

for type in widthtype.unique():
    mask = widthtype == type
    if type ==1:
       ax7.scatter(uhc_mean[mask_pho&mask],cmespeed[mask_pho&mask],color=cmap(5),marker='o',facecolor='none',s=30)
       ax7.scatter(uhc_mean[mask&mask_sep1], cmespeed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       coefficients = np.polyfit(np.log10(uhc_mean[mask_pho&mask]), np.log10(cmespeed[mask_pho&mask]), 1)
       corr_coefficient_none,p_value_none=pearsonr(np.log10(uhc_mean[mask_pho&mask]),np.log10(cmespeed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(uhc_mean[mask_pho].min()), np.log10(uhc_mean[mask_pho].max()), 100)
       y_fit = polynomial(x_fit)
       ax7.plot(10**x_fit, 10**y_fit, color=smap(1), linestyle='solid',alpha=1,linewidth=0.5,label='r={:.2f}-None Halo'.format(corr_coefficient_none))
       num_bins = 10
       bin_width = (np.log10(uhc_mean[mask_pho].max()) - np.log10(uhc_mean[mask_pho].min())) / num_bins
       bins0 = np.arange(np.log10(uhc_mean[mask_pho].min()), np.log10(uhc_mean[mask_pho].max()) + bin_width, bin_width)
       hist, bin_edges = np.histogram(np.log10(uhc_mean[mask_pho & mask]), bins=bins0)
       axx7.bar(bin_edges[:-1], hist / 86, width=bin_width, align='edge', color=cmap(5), alpha=0.4)
       axx7.plot(np.linspace(0, 100) * 0 + np.log10(uhc_mean[mask_pho & mask].mean()), np.linspace(0, 100),
                 color=cmap(5),
                 linestyle='--', label='Mean value={:.2g}'.format(uhc_mean[mask_pho & mask].mean()))
    elif type ==2:
       ax7.scatter(uhc_mean[mask_pho&mask],cmespeed[mask_pho&mask], color=cmap(5), marker='^',s=30)
       ax7.scatter(uhc_mean[mask&mask_sep1],cmespeed[mask&mask_sep1],color=cmap(1),marker='^',s=30)
       coefficients = np.polyfit(np.log10(uhc_mean[mask_pho&mask]), np.log10(cmespeed[mask_pho&mask]), 1)
       corr_coefficient_halo, p_value_halo = pearsonr(uhc_mean[mask_pho&mask], np.log10(cmespeed[mask_pho & mask]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       ax7.plot(10**x_fit, 10 ** y_fit, color=smap(1), linestyle='--', alpha=1, linewidth=2,
                 label='r={:.2f}-Halo'.format(corr_coefficient_halo))
       hist, bin_edges = np.histogram(np.log10(uhc_mean[mask_pho & mask]), bins=bins0)
       axx7.bar(bin_edges[:-1], hist / 51, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       axx7.plot(np.linspace(0, 100) * 0 + np.log10(uhc_mean[mask_pho & mask].mean()), np.linspace(0, 100),
                 color=cmap(3),
                 linestyle='--', label='Mean value={:.2g}'.format(uhc_mean[mask_pho & mask].mean()))
axx7.set_ylim(0,1)
axx7.set_ylabel('Count Rate')
axx7.set_xlabel('UHC_MEAN[G^2 m^-1]')
axx7.set_xticks([-3,-2,-1])
axx7.set_xticklabels(['$10^{-3}$','$10^{-2}$','$10^{-1}$'])
axx7.legend(fontsize=8)

for type in widthtype.unique():
    mask = widthtype == type
    if type ==1:
       ax8.scatter(hc_total[mask_pho&mask],cmespeed[mask_pho&mask],color=cmap(5),marker='o',facecolor='none',s=30)
       ax8.scatter(hc_total[mask&mask_sep1], cmespeed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       coefficients = np.polyfit(np.log10(hc_total[mask_pho&mask]), np.log10(cmespeed[mask_pho&mask]), 1)
       corr_coefficient_none,p_value_none=pearsonr(np.log10(hc_total[mask_pho&mask]),np.log10(cmespeed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(hc_total[mask_pho].min()), np.log10(hc_total[mask_pho].max()), 100)
       y_fit = polynomial(x_fit)
       ax8.plot(10**x_fit, 10**y_fit, color=smap(1), linestyle='solid',alpha=1,linewidth=0.5,label='r={:.2f}-None Halo'.format(corr_coefficient_none))
       num_bins = 10
       bin_width = (np.log10(hc_total[mask_pho].max()) - np.log10(hc_total[mask_pho].min())) / num_bins
       bins0 = np.arange(np.log10(hc_total[mask_pho].min()), np.log10(hc_total[mask_pho].max()) + bin_width, bin_width)
       hist, bin_edges = np.histogram(np.log10(hc_total[mask_pho & mask]), bins=bins0)
       axx8.bar(bin_edges[:-1], hist / 86, width=bin_width, align='edge', color=cmap(5), alpha=0.4)
       axx8.plot(np.linspace(0, 100) * 0 + np.log10(hc_total[mask_pho & mask].mean()), np.linspace(0, 100),
                 color=cmap(5),
                 linestyle='--', label='Mean value={:.2g}'.format(hc_total[mask_pho & mask].mean()))
    elif type ==2:
       ax8.scatter(hc_total[mask_pho&mask],cmespeed[mask_pho&mask], color=cmap(5), marker='^',s=30)
       ax8.scatter(hc_total[mask&mask_sep1],cmespeed[mask&mask_sep1],color=cmap(1),marker='^',s=30)
       coefficients = np.polyfit(np.log10(hc_total[mask_pho&mask]), np.log10(cmespeed[mask_pho&mask]), 1)
       corr_coefficient_halo, p_value_halo = pearsonr(np.log10(hc_total[mask_pho&mask]), np.log10(cmespeed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       ax8.plot(10**x_fit, 10 ** y_fit, color=smap(5), linestyle='solid', alpha=1, linewidth=0.5,
                 label='r={:.2f}-Halo'.format(corr_coefficient_halo))
       hist, bin_edges = np.histogram(np.log10(hc_total[mask_pho & mask]), bins=bins0)
       axx8.bar(bin_edges[:-1], hist / 51, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       axx8.plot(np.linspace(0, 100) * 0 + np.log10(hc_total[mask_pho & mask].mean()), np.linspace(0, 100),
                 color=cmap(3),
                 linestyle='--', label='Mean value={:.2g}'.format(hc_total[mask_pho & mask].mean()))
axx8.set_ylim(0,1)
axx8.set_ylabel('Count Rate')
axx8.set_xlabel('UHC_MEAN[G^2 m^-1]')
axx8.set_xticks([-2,-1,0,1,2,3])
axx8.set_xticklabels(['$10^{-2}$','$10^{-1}$','$10^{0}$','$10^{1}$','$10^{2}$', '$10^{3}$'])
axx8.legend(fontsize=8)
for type in widthtype.unique():
    mask = widthtype == type
    if type ==1:
       ax9.scatter(gbh_mean[mask_pho&mask],cmespeed[mask_pho&mask],color=cmap(5),marker='o',facecolor='none',s=30)
       ax9.scatter(gbh_mean[mask&mask_sep1], cmespeed[mask & mask_sep1], color=cmap(1), marker='o', s=30)

       coefficients = np.polyfit(np.log10(gbh_mean[mask_pho&mask]), np.log10(cmespeed[mask_pho&mask]), 1)
       corr_coefficient_none,p_value_none=pearsonr(np.log10(gbh_mean[mask_pho&mask]),np.log10(cmespeed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(gbh_mean[mask_pho].min()), np.log10(gbh_mean[mask_pho].max()), 100)
       y_fit = polynomial(x_fit)
       ax9.plot(10**x_fit, 10**y_fit, color=smap(1), linestyle='solid',alpha=1,linewidth=0.5,label='r={:.2f}-None Halo'.format(corr_coefficient_none))
       bin_width = (np.log10(gbh_mean[mask_pho].max()) - np.log10(gbh_mean[mask_pho].min())) / num_bins
       bins0 = np.arange(np.log10(gbh_mean[mask_pho].min()), np.log10(gbh_mean[mask_pho].max()) + bin_width, bin_width)
       hist, bin_edges = np.histogram(np.log10(gbh_mean[mask_pho & mask]), bins=bins0)
       axx9.bar(bin_edges[:-1], hist / 86, width=bin_width, align='edge', color=cmap(5), alpha=0.4)
       axx9.plot(np.linspace(0, 100) * 0 + np.log10(gbh_mean[mask_pho & mask].mean()), np.linspace(0, 100),
                 color=cmap(5),
                 linestyle='--', label='Mean value={:.2g}'.format(gbh_mean[mask_pho & mask].mean()))
    elif type ==2:
       ax9.scatter(gbh_mean[mask_pho&mask],cmespeed[mask_pho&mask], color=cmap(5), marker='^',s=30)
       ax9.scatter(gbh_mean[mask&mask_sep1],cmespeed[mask&mask_sep1],color=cmap(1),marker='^',s=30)
       coefficients = np.polyfit(np.log10(gbh_mean[mask_pho&mask]), np.log10(cmespeed[mask_pho&mask]), 1)
       corr_coefficient_halo, p_value_halo = pearsonr(np.log10(gbh_mean[mask_pho&mask]), np.log10(cmespeed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       ax9.plot(10**x_fit, 10 ** y_fit, color=smap(5), linestyle='solid', alpha=1, linewidth=0.5,
                 label='r={:.2f}-Halo'.format(corr_coefficient_halo))
       hist, bin_edges = np.histogram(np.log10(gbh_mean[mask_pho & mask]), bins=bins0)
       axx9.bar(bin_edges[:-1], hist / 51, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       axx9.plot(np.linspace(0, 100) * 0 + np.log10(gbh_mean[mask_pho & mask].mean()), np.linspace(0, 100),
                 color=cmap(3),linestyle='--', label='Mean value={:.2g}'.format(gbh_mean[mask_pho & mask].mean()))
axx9.set_ylim(0,1)
axx9.set_ylabel('Count Rate')
axx9.set_xlabel('GBH_MEAN[G m^-1]')
axx9.set_xticks([-4.3,-4.0,-3.7])
axx9.set_xticklabels(['$10^{-4.3}$','$10^{-4}$','$10^{-3.7}$'])
axx9.legend(fontsize=8)


for type in widthtype.unique():
    mask = widthtype == type
    if type ==1:
       ax10.scatter(abs(alp[mask_pho&mask]),cmespeed[mask_pho&mask],color=cmap(5),marker='o',facecolor='none',s=30)
       ax10.scatter(abs(alp[mask&mask_sep1]), cmespeed[mask & mask_sep1], color=cmap(1), marker='o', s=30)

       coefficients = np.polyfit(abs(alp[mask_pho&mask]), np.log10(cmespeed[mask_pho&mask]), 1)
       corr_coefficient_none,p_value_none=pearsonr(abs(alp[mask_pho&mask]),np.log10(cmespeed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(abs(alp[mask_pho]).min(), abs(alp[mask_pho].max()), 100)
       y_fit = polynomial(x_fit)
       ax10.plot(x_fit, 10**y_fit, color=smap(1), linestyle='solid',alpha=1,linewidth=0.5,label='r={:.2f}-None Halo'.format(corr_coefficient_none))
       bin_width = (0.4) / num_bins
       bins0 = np.arange(-0.2, 0.2 + bin_width, bin_width)
       hist, bin_edges = np.histogram(abs(alp[mask_pho & mask]), bins=bins0)
       axx10.bar(bin_edges[:-1], hist / 86, width=bin_width, align='edge', color=cmap(5), alpha=0.4)
       axx10.plot(np.linspace(0, 100) * 0 + abs(alp[mask_pho & mask]).mean(), np.linspace(0, 100),
                 color=cmap(5),
                 linestyle='--', label='Mean value={:.2g}'.format(abs(alp[mask_pho & mask]).mean()))
    elif type ==2:
       ax10.scatter(abs(alp[mask_pho&mask]),cmespeed[mask_pho&mask], color=cmap(5), marker='^',s=30)
       ax10.scatter(abs(alp[mask&mask_sep1]),cmespeed[mask&mask_sep1],color=cmap(1),marker='^',s=30)
       coefficients = np.polyfit(abs(alp[mask_pho&mask]), np.log10(cmespeed[mask_pho&mask]), 1)
       corr_coefficient_halo, p_value_halo = pearsonr(abs(alp[mask_pho&mask]), np.log10(cmespeed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       ax10.plot(x_fit, 10 ** y_fit, color=smap(5), linestyle='solid', alpha=1, linewidth=0.5,
                 label='r={:.2f}-Halo'.format(corr_coefficient_halo))
       hist, bin_edges = np.histogram(abs(alp[mask_pho & mask]), bins=bins0)
       axx10.bar(bin_edges[:-1], hist / 51, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       axx10.plot(np.linspace(0, 100) * 0 + abs(alp[mask_pho & mask]).mean(), np.linspace(0, 100),
                  color=cmap(3),linestyle='--', label='Mean value={:.2g}'.format(abs(alp[mask_pho & mask]).mean()))
axx10.set_ylim(0,1)
axx10.set_ylabel('Count Rate')
axx10.set_xlabel('ALP_MEAN [Mm^-1]')
axx10.set_xticks([-0.2,-0.1,0,0.1,0.2])
axx10.set_xticklabels(['-0.2','-0.1', '0','0.1','0.2'])
axx10.legend(fontsize=8)

for type in widthtype.unique():
    mask = widthtype == type
    if type ==1:
       ax11.scatter(nl[mask_pho&mask],cmespeed[mask_pho&mask],color=cmap(5),marker='o',facecolor='none',s=30)
       ax11.scatter(nl[mask&mask_sep1], cmespeed[mask & mask_sep1], color=cmap(1), marker='o', s=30)

       coefficients = np.polyfit(nl[mask_pho&mask], np.log10(cmespeed[mask_pho&mask]), 1)
       corr_coefficient_none,p_value_none=pearsonr(nl[mask_pho&mask],np.log10(cmespeed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(nl[mask_pho].min(), nl[mask_pho].max(), 100)
       y_fit = polynomial(x_fit)
       ax11.plot(x_fit, 10**y_fit, color=smap(1), linestyle='solid',alpha=1,linewidth=0.5,label='r={:.2f}-None Halo'.format(corr_coefficient_none))
       bin_width = (nl[mask_pho].max() - nl[mask_pho].min()) / num_bins
       bins0 = np.arange(nl[mask_pho].min(), nl[mask_pho].max() + bin_width, bin_width)
       hist, bin_edges = np.histogram(nl[mask_pho & mask], bins=bins0)
       axx11.bar(bin_edges[:-1], hist / 86, width=bin_width, align='edge', color=cmap(5), alpha=0.4)
       axx11.plot(np.linspace(0, 100) * 0 + nl[mask_pho & mask].mean(), np.linspace(0, 100),
                  color=cmap(5),
                  linestyle='--', label='Mean value={:.2g}'.format(nl[mask_pho & mask].mean()))
    elif type ==2:
       ax11.scatter(nl[mask_pho&mask],cmespeed[mask_pho&mask], color=cmap(5), marker='^',s=30)
       ax11.scatter(nl[mask&mask_sep1],cmespeed[mask&mask_sep1],color=cmap(1),marker='^',s=30)
       coefficients = np.polyfit(nl[mask_pho&mask], np.log10(cmespeed[mask_pho&mask]), 1)
       corr_coefficient_halo, p_value_halo = pearsonr(nl[mask_pho&mask], np.log10(cmespeed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       ax11.plot(x_fit, 10 ** y_fit, color=smap(5), linestyle='solid', alpha=1, linewidth=0.5,
                 label='r={:.2f}-Halo'.format(corr_coefficient_halo))
       hist, bin_edges = np.histogram(nl[mask_pho & mask], bins=bins0)
       axx11.bar(bin_edges[:-1], hist / 51, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       axx11.plot(np.linspace(0, 100) * 0 + nl[mask_pho & mask].mean(), np.linspace(0, 100),
                  color=cmap(3),
                  linestyle='--', label='Mean value={:.2g}'.format(nl[mask_pho & mask].mean()))
axx11.set_ylim(0,1)
axx11.set_ylabel('Count Rate')
axx11.set_xlabel('LPIL [Mm]')
axx11.set_xticks([0,50,100,150,200])
axx11.set_xticklabels(['0','50','100','150','200'])
axx11.legend(fontsize=8)


'''for type in widthtype.unique():
    mask = widthtype == type
    if type ==1:
       ax12.scatter(thermal[mask_cme&mask],cmespeed[mask_cme&mask],color=cmap(5),marker='o',facecolor='none',s=30)
       ax12.scatter(thermal[mask&mask_sep1], cmespeed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       coefficients = np.polyfit(np.log10(thermal[mask_cme&mask]), np.log10(cmespeed[mask_cme & mask]), 1)
       corr_coefficient_none,p_value_none=pearsonr(np.log10(thermal[mask_cme&mask]),np.log10(cmespeed[mask_cme&mask]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(thermal[mask_cme&mask].min()), np.log10(thermal[mask_cme&mask].max()), 100)
       y_fit = polynomial(x_fit)
       ax12.plot(10**x_fit, 10**y_fit, color=smap(1), linestyle='solid',alpha=1,linewidth=0.5,label='r={:.2f}-None Halo'.format(corr_coefficient_none))
    elif type ==2:
       ax12.scatter(thermal[mask_cme&mask],cmespeed[mask_cme&mask], color=cmap(5), marker='^',s=30)
       ax12.scatter(thermal[mask&mask_sep1],cmespeed[mask&mask_sep1],color=cmap(1),marker='^',s=30)
       coefficients = np.polyfit(np.log10(thermal[mask_cme&mask]), np.log10(cmespeed[mask_cme & mask]), 1)
       corr_coefficient_halo, p_value_halo = pearsonr(np.log10(thermal[mask_cme&mask]), np.log10(cmespeed[mask_cme & mask]))
       polynomial = np.poly1d(coefficients)
       y_fit = polynomial(x_fit)
       ax12.plot(10**x_fit, 10 ** y_fit, color=smap(5), linestyle='solid', alpha=1, linewidth=0.5,
                 label='r={:.2f}-Halo'.format(corr_coefficient_halo))'''
ax1.plot(np.linspace(0,1e20,100),np.linspace(0,1e20,100)*0+1000,linestyle='--',alpha=1,linewidth=0.8,color=cmap(1),label='V=1000km/s')
ax1.plot(np.linspace(0,1e20,100),np.linspace(0,1e20,100)*0+500,linestyle='-',alpha=1,linewidth=0.8,color=cmap(1),label='V=500km/s')
ax1.set_xscale('log')
ax1.set_yscale('log')
#ax1.set_xlim(1e4,1e5)
'''
ax1.set_xticks([10**(-6), 10**(-5), 10**(-4), 10**(-3)])
ax1.set_yticks([10**2,10**3,10**4])
ax1.set_xticklabels(['$10^{-6}$', '$10^{-5}$', '$10^{-4}$', '$10^{-3}$'])
ax1.set_yticklabels(['$10^{2}$','$10^{3}$','$10^{4}$'])'''
ax1.set_xlabel('E_TOTAL[erg cm^-1] ')
ax1.set_ylabel('Vcme(km/s)')
ax1.legend(fontsize=8)


'''ax2.plot(np.linspace(0,30),np.linspace(0,30)*0+1000,linestyle='--',alpha=1,linewidth=0.8,color=cmap(1))
ax2.plot(np.linspace(0,30),np.linspace(0,30)*0+500,linestyle='-',alpha=1,linewidth=0.8,color=cmap(1))
#ax2.set_xscale('log')
ax2.set_xlim(7,25)
ax2.set_yscale('log')
ax2.set_xticks([10,20])
ax2.set_yticks([10**2,10**3,10**4])
ax2.set_xticklabels(['10', '20'])
ax2.set_yticklabels(['2','3','4'])
ax2.set_xlabel('Peak Temperature[MK]')
ax2.legend(fontsize=8)'''


ax2.plot(np.linspace(1e15,1e25),np.linspace(1e15,1e25)*0+1000,linestyle='--',alpha=1,linewidth=0.8,color=cmap(1))
ax2.plot(np.linspace(1e15,1e25),np.linspace(1e15,1e25)*0+500,linestyle='-',alpha=1,linewidth=0.8,color=cmap(1))
ax2.set_xscale('log')
ax2.set_xlim(10**(15.5),1e20)
ax2.set_yscale('log')
'''ax2.set_xlim(1e-3,100)
ax2.set_xticks([10**(0), 10**(1)])
ax2.set_yticks([10**2,10**3,10**4])
ax2.set_xticklabels(['$10^{0}$', '$10^{1}$'])
ax2.set_yticklabels(['$10^{2}$','$10^{3}$','$10^{4}$'])'''
ax2.set_xlabel('AREA_HED[CM^2]')
ax2.legend(fontsize=8)

ax3.plot(np.linspace(1e17,1e23),np.linspace(1e17,1e23)*0+1000,linestyle='--',alpha=1,linewidth=0.8,color=cmap(1))
ax3.plot(np.linspace(1e17,1e23),np.linspace(1e17,1e23)*0+500,linestyle='-',alpha=1,linewidth=0.8,color=cmap(1))
ax3.set_yscale('log')
ax3.set_xlim(10**(17.5),10**(22.5))
ax3.set_xscale('log')
'''ax3.set_xticks([0,200,400])
ax3.set_yticks([10**2,10**3,10**4])
ax3.set_xticklabels(['0','200','400'])
ax3.set_yticklabels(['$10^{2}$','$10^{3}$','$10^{4}$'])'''
ax3.set_xlabel('Flux_HED [Mx]')
#ax3.legend(fontsize=8)



ax4.plot(np.linspace(0,100),np.linspace(0,100)*0+1000,linestyle='--',alpha=1,linewidth=0.8,color=cmap(1))
ax4.plot(np.linspace(0,100),np.linspace(0,100)*0+500,linestyle='-',alpha=1,linewidth=0.8,color=cmap(1))
ax4.set_yscale('log')
ax4.set_xlim(20,80)
'''ax4.set_xticks([10**(22.0),10**(23.0)])
ax4.set_yticks([10**2,10**3,10**4])
ax4.set_xticklabels(['$10^{22}$','$10^{23}$'])
ax4.set_yticklabels(['$10^{2}$','$10^{3}$','$10^{4}$'])'''
ax4.set_xlabel('SHEAR[DEG]')
ax4.set_ylabel('Vcme(km/s)')
ax4.legend(fontsize=8)


ax5.plot(np.linspace(0,100),np.linspace(0,100)*0+1000,linestyle='--',alpha=1,linewidth=0.8,color=cmap(1))
ax5.plot(np.linspace(0,100),np.linspace(0,100)*0+500,linestyle='-',alpha=1,linewidth=0.8,color=cmap(1))
ax5.set_xscale('log')
ax5.set_yscale('log')
ax5.set_xlim(10**(-2.2),10**(-1.8))
ax5.set_xticks([10**(-2.1),10**(-2.0),10**(-1.9)])
ax5.set_xticklabels(['$10^{-2.1}$','$10^{-2.0}$','$10^{-1.9}$'])
ax5.set_xlabel('UJ_MEAN[mA m^-2]')
ax5.legend(fontsize=8)


ax6.plot(np.linspace(0,1e20),np.linspace(0,1e20)*0+1000,linestyle='--',alpha=1,linewidth=0.8,color=cmap(1))
ax6.plot(np.linspace(0,1e20),np.linspace(0,1e20)*0+500,linestyle='-',alpha=1,linewidth=0.8,color=cmap(1))
ax6.set_xscale('log')
ax6.set_yscale('log')
ax6.set_xlim(10**(9.5),10**(14))
'''ax6.set_xticks([10**(18.0),10**(19.0),10**(20.0)])
ax6.set_yticks([10**2,10**3,10**4])
ax6.set_xticklabels(['$10^{18}$','$10^{19}$','$10^{20}$'])
ax6.set_yticklabels(['$10^{2}$','$10^{3}$','$10^{4}$'])'''
ax6.set_xlabel('J_TOTAL[A]')

ax6.legend(fontsize=8)

'''ax7.plot(np.linspace(10e16,10e23),np.linspace(10e17,10e24)*0+1000,linestyle='--',alpha=1,linewidth=0.8,color=cmap(1))
ax7.plot(np.linspace(10e16,10e23),np.linspace(10e17,10e24)*0+500,linestyle='-',alpha=1,linewidth=0.8,color=cmap(1))
ax7.set_xlim(10**19.4,10**20.3)
ax7.set_xscale('log')
ax7.set_yscale('log')
ax7.set_xticks([10**(19.5),10**(20.0),10**(20.5)])
ax7.set_yticks([10**2,10**3,10**4])
ax7.set_xticklabels(['19.5','20.0','20.5'])
ax7.set_yticklabels(['2','3','4'])
ax7.set_xlabel('AR area [cm^2]')
ax7.legend(fontsize=8)'''

ax7.plot(np.linspace(0,1e20),np.linspace(0,1e20)*0+1000,linestyle='--',alpha=1,linewidth=0.8,color=cmap(1))
ax7.plot(np.linspace(0,1e20),np.linspace(0,1e20)*0+500,linestyle='-',alpha=1,linewidth=0.8,color=cmap(1))
ax7.set_xscale('log')
ax7.set_yscale('log')
ax7.set_xlim(10**(-3),10**(-1))
'''ax7.set_xticks([10**(18.5),10**(19.0),10**(19.5)])
ax7.set_yticks([10**2,10**3,10**4])
ax7.set_xticklabels(['$10^{18.5}$','$10^{19}$','$10^{19.5}$'])
ax7.set_yticklabels(['$10^{2}$','$10^{3}$','$10^{4}$'])'''
ax7.set_xlabel('UHC_MEAN[G^2 m^-1]')
ax7.set_ylabel('Vcme(km/s)')
ax7.legend(fontsize=8)

ax8.plot(np.linspace(0,1e20),np.linspace(0,1e20)*0+1000,linestyle='--',alpha=1,linewidth=0.8,color=cmap(1))
ax8.plot(np.linspace(0,1e20),np.linspace(0,1e20)*0+500,linestyle='-',alpha=1,linewidth=0.8,color=cmap(1))
ax8.set_yscale('log')
ax8.set_xscale('log')
ax8.set_xlim(10**(-2),10**(3))
'''
ax8.set_xticks([10,20,30,40,50])
ax8.set_yticks([10**2,10**4,10**4])
ax8.set_xticklabels(['10','20','30','40','50'])
ax8.set_yticklabels(['$10^{2}$','$10^{3}$','$10^{4}$'])'''
ax8.set_xlabel('HC_TOTAL[G^2 m^-1]')
ax8.legend(fontsize=8)



ax9.plot(np.linspace(0,1e20),np.linspace(0,1e20)*0+1000,linestyle='--',alpha=1,linewidth=0.8,color=cmap(1))
ax9.plot(np.linspace(0,1e20),np.linspace(0,1e20)*0+500,linestyle='-',alpha=1,linewidth=0.8,color=cmap(1))
ax9.set_yscale('log')
ax9.set_xscale('log')
ax9.set_xlim(10**(-4.22),10**(-3.7))
ax9.set_xticks([10**(-4.2),10**(-4.0),10**(-3.8)])


#ax9.set_xticklabels(['10','20','30'])
ax9.set_xticklabels(['$10^{-4.3}$','$10^{-4.0}$','$10^{-3.8}$'])
ax9.set_xlabel('GBH_MEAN[G m^-1]')
ax9.legend(fontsize=8)

ax10.plot(np.linspace(-20,1e20),np.linspace(-20,1e20)*0+1000,linestyle='--',alpha=1,linewidth=0.8,color=cmap(1))
ax10.plot(np.linspace(-20,1e20),np.linspace(-20,1e20)*0+500,linestyle='-',alpha=1,linewidth=0.8,color=cmap(1))
ax10.set_yscale('log')

ax10.set_xlim(0,0.2)
'''
ax8.set_xticks([10,20,30,40,50])
ax8.set_yticks([10**2,10**4,10**4])
ax8.set_xticklabels(['10','20','30','40','50'])
ax8.set_yticklabels(['$10^{2}$','$10^{3}$','$10^{4}$'])'''
ax10.set_xlabel('ALP_MEAN [Mm^-1]')
ax10.legend(fontsize=8)

ax11.plot(np.linspace(-20,1e20),np.linspace(-20,1e20)*0+1000,linestyle='--',alpha=1,linewidth=0.8,color=cmap(1))
ax11.plot(np.linspace(-20,1e20),np.linspace(-20,1e20)*0+500,linestyle='-',alpha=1,linewidth=0.8,color=cmap(1))
ax11.set_yscale('log')

ax11.set_xlim(-20,200)
'''
ax8.set_xticks([10,20,30,40,50])
ax8.set_yticks([10**2,10**4,10**4])
ax8.set_xticklabels(['10','20','30','40','50'])
ax8.set_yticklabels(['$10^{2}$','$10^{3}$','$10^{4}$'])'''
ax11.set_xlabel('LPIL [Mm]')
ax11.legend(fontsize=8)

plt.show()
