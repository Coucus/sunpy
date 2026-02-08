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

df1 = pd.read_excel('/Users/duan/Desktop/Finalfig/SolarErupDB_Kazachenko2023_V2_back.xlsx')

# 定义速度的范围和标签
bins = [0,359,float('inf')]
labels = [1,2]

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
Unsigned = df1['Unsigned AR flux [Mx]']

mask_pho =  ~np.isnan(E_total)
mask_nl = nl != 0
mask_cme =  ~np.isnan(cmespeed)
mask_sep = sep !=1
mask_sep1 = sep == 1
ratio = abs(alp[mask_pho &mask_cme])/Unsigned[mask_pho & mask_cme]

widthtype = pd.cut(width[mask_cme], bins=bins, labels=labels, right=False)




fig8 = plt.figure(figsize=(16,10))
g1= fig8.add_subplot(3,3,1)
g2= fig8.add_subplot(3,3,2)
g3= fig8.add_subplot(3,3,3)
g4= fig8.add_subplot(3,3,4)
g5= fig8.add_subplot(3,3,5)
g6= fig8.add_subplot(3,3,6)
g7= fig8.add_subplot(3,3,7)



for type in widthtype.unique():
    mask = widthtype == type
    if type ==1:
       g1.scatter(nl[mask_nl&mask_sep&mask_pho&mask],flux[mask_nl&mask_sep&mask_pho&mask],color=cmap(5),marker='o',facecolor='none',s=30,label='None Halo')

       '''coefficients = np.polyfit(np.log10(nl[mask_nl&mask_pho]), np.log10(flux[mask_nl&mask_pho]), 1)
       corr_coefficient_none, p_value_none = pearsonr(np.log10(nl[mask_nl&mask_pho]), np.log10(flux[mask_nl&mask_pho]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(nl[mask_nl&mask_pho].min()), np.log10(nl[mask_nl&mask_pho].max()), 100)
       y_fit = polynomial(x_fit)
       g1.plot(10 ** x_fit, 10**y_fit, color=smap(1), linestyle='--', alpha=0.5, linewidth=2,
                label='r={:.2f}-All'.format(corr_coefficient_none))
       coefficients = np.polyfit(np.log10(nl[mask_nl & mask_pho&mask_sep]), np.log10(flux[mask_nl & mask_pho&mask_sep]), 1)
       corr_coefficient_none, p_value_none = pearsonr(np.log10(nl[mask_nl & mask_pho&mask_sep]),
                                                      np.log10(flux[mask_nl & mask_pho&mask_sep]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(nl[mask_nl & mask_pho&mask_sep].min()), np.log10(nl[mask_nl & mask_pho&mask_sep].max()), 100)
       y_fit = polynomial(x_fit)
       g1.plot(10 ** x_fit, 10 ** y_fit, color=amap(8), linestyle='--', alpha=0.5, linewidth=2,
               label='r={:.2f}-No sep'.format(corr_coefficient_none))'''


       g2.scatter(E_total[ mask_sep & mask_pho&mask], flux[ mask_sep & mask_pho&mask], color=cmap(5), marker='o',
                  facecolor='none', s=30)
       '''coefficients = np.polyfit(np.log10(E_total[mask_pho]), np.log10(flux[mask_pho]), 1)
       corr_coefficient_none, p_value_none = pearsonr(np.log10(E_total[mask_pho]),
                                                      np.log10(flux[mask_pho]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(E_total[ mask_pho].min()), np.log10(E_total[ mask_pho].max()), 100)
       y_fit = polynomial(x_fit)
       g2.plot(10 ** x_fit, 10 ** y_fit, color=smap(1), linestyle='--', alpha=0.5, linewidth=2,
               label='r={:.2f}-All'.format(corr_coefficient_none))
       coefficients = np.polyfit(np.log10(E_total[mask_pho & mask_sep]),
                                 np.log10(flux[ mask_pho & mask_sep]), 1)
       corr_coefficient_none, p_value_none = pearsonr(np.log10(E_total[ mask_pho & mask_sep]),
                                                      np.log10(flux[ mask_pho & mask_sep]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(E_total[ mask_pho & mask_sep].min()),
                           np.log10(E_total[ mask_pho & mask_sep].max()), 100)
       y_fit = polynomial(x_fit)
       g2.plot(10 ** x_fit, 10 ** y_fit, color=amap(8), linestyle='--', alpha=0.5, linewidth=2,
               label='r={:.2f}-No sep'.format(corr_coefficient_none))'''

       g3.scatter(flux_hed[mask_sep & mask_pho&mask], flux[mask_sep & mask_pho&mask], color=cmap(5), marker='o',
                  facecolor='none', s=30)
       '''coefficients = np.polyfit(np.log10(flux_hed[mask_pho]), np.log10(flux[mask_pho]), 1)
       corr_coefficient_none, p_value_none = pearsonr(np.log10(flux_hed[mask_pho]),
                                                      np.log10(flux[mask_pho]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(flux_hed[mask_nl & mask_pho].min()), np.log10(flux_hed[mask_nl & mask_pho].max()),
                           100)
       y_fit = polynomial(x_fit)
       g3.plot(10 ** x_fit, 10 ** y_fit, color=smap(1), linestyle='--', alpha=0.5, linewidth=2,
               label='r={:.2f}-All'.format(corr_coefficient_none))
       coefficients = np.polyfit(np.log10(flux_hed[mask_pho & mask_sep]),
                                 np.log10(flux[mask_pho & mask_sep]), 1)
       corr_coefficient_none, p_value_none = pearsonr(np.log10(flux_hed[mask_pho & mask_sep]),
                                                      np.log10(flux[mask_pho & mask_sep]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(flux_hed[mask_pho & mask_sep].min()),
                           np.log10(flux_hed[mask_pho & mask_sep].max()), 100)
       y_fit = polynomial(x_fit)
       g3.plot(10 ** x_fit, 10 ** y_fit, color=amap(8), linestyle='--', alpha=0.5, linewidth=2,
               label='r={:.2f}-No sep'.format(corr_coefficient_none))'''

       g4.scatter(area_hed[mask_sep & mask_pho&mask], flux[mask_sep & mask_pho&mask], color=cmap(5), marker='o',
                  facecolor='none', s=30)
       '''coefficients = np.polyfit(np.log10(area_hed[mask_pho]), np.log10(flux[mask_pho]), 1)
       corr_coefficient_none, p_value_none = pearsonr(np.log10(area_hed[mask_pho]),
                                                      np.log10(flux[mask_pho]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(area_hed[mask_nl & mask_pho].min()), np.log10(area_hed[mask_nl & mask_pho].max()),
                           100)
       y_fit = polynomial(x_fit)
       g4.plot(10 ** x_fit, 10 ** y_fit, color=smap(1), linestyle='--', alpha=0.5, linewidth=2,
               label='r={:.2f}-All'.format(corr_coefficient_none))
       coefficients = np.polyfit(np.log10(area_hed[mask_pho & mask_sep]),
                                 np.log10(flux[mask_pho & mask_sep]), 1)
       corr_coefficient_none, p_value_none = pearsonr(np.log10(area_hed[mask_pho & mask_sep]),
                                                      np.log10(flux[mask_pho & mask_sep]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(area_hed[mask_pho & mask_sep].min()),
                           np.log10(area_hed[mask_pho & mask_sep].max()), 100)
       y_fit = polynomial(x_fit)
       g4.plot(10 ** x_fit, 10 ** y_fit, color=amap(8), linestyle='--', alpha=0.5, linewidth=2,
               label='r={:.2f}-No sep'.format(corr_coefficient_none))'''

       g5.scatter(abs(alp[mask_sep & mask_pho&mask]), flux[mask_sep & mask_pho&mask], color=cmap(5), marker='o',
                  facecolor='none', s=30)
       '''coefficients = np.polyfit(abs(alp[mask_pho]), np.log10(flux[mask_pho]), 1)
       corr_coefficient_none, p_value_none = pearsonr(abs(alp[mask_pho]),
                                                      np.log10(flux[mask_pho]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(0, 0.25,
                           100)
       y_fit = polynomial(x_fit)
       g5.plot( x_fit, 10 ** y_fit, color=smap(1), linestyle='--', alpha=0.5, linewidth=2,
               label='r={:.2f}-All'.format(corr_coefficient_none))
       coefficients = np.polyfit(abs(alp[mask_pho & mask_sep]),
                                 np.log10(flux[mask_pho & mask_sep]), 1)
       corr_coefficient_none, p_value_none = pearsonr(abs(alp[mask_pho & mask_sep]),
                                                      np.log10(flux[mask_pho & mask_sep]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(0, 0.25,
                         100)
       y_fit = polynomial(x_fit)
       g5.plot( x_fit, 10 ** y_fit, color=amap(8), linestyle='--', alpha=0.5, linewidth=2,
               label='r={:.2f}-No sep'.format(corr_coefficient_none))'''

       g6.scatter(j_t[mask_sep & mask_pho&mask], flux[mask_sep & mask_pho&mask], color=cmap(5), marker='o',
                  facecolor='none', s=30)
       '''coefficients = np.polyfit(np.log10(j_t[mask_pho]), np.log10(flux[mask_pho]), 1)
       corr_coefficient_none, p_value_none = pearsonr(np.log10(j_t[mask_pho]),
                                                      np.log10(flux[mask_pho]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(j_t[mask_pho].min()),
                           np.log10(j_t[mask_pho].max())
                           , 100)
       y_fit = polynomial(x_fit)
       g6.plot(10**x_fit, 10 ** y_fit, color=smap(1), linestyle='--', alpha=0.5, linewidth=2,
               label='r={:.2f}-All'.format(corr_coefficient_none))
       coefficients = np.polyfit(np.log10(j_t[mask_pho & mask_sep]),
                                 np.log10(flux[mask_pho & mask_sep]), 1)
       corr_coefficient_none, p_value_none = pearsonr(np.log10(j_t[mask_pho & mask_sep]),
                                                      np.log10(flux[mask_pho & mask_sep]))
       polynomial = np.poly1d(coefficients)

       y_fit = polynomial(x_fit)
       g6.plot(10**x_fit, 10 ** y_fit, color=amap(8), linestyle='--', alpha=0.5, linewidth=2,
               label='r={:.2f}-No sep'.format(corr_coefficient_none))'''
       g7.scatter(ratio[mask], flux[mask&mask_pho], color=cmap(5), marker='o',s=30,facecolor='none')
    elif type ==2:
        g1.scatter(nl[mask_nl&mask_pho&mask],flux[mask_nl &mask_pho&mask], color=cmap(1), marker='^',s=30, facecolor='none',label='Halo')
        g1.scatter(nl[mask_nl & mask_sep1 & mask_pho & mask], flux[mask_nl & mask_sep1 & mask_pho & mask],
                   color=cmap(1), marker='^', s=30, label='SEP (All Halo)')
        '''coefficients = np.polyfit(np.log10(nl[mask_nl & mask_sep1 & mask_pho]),
                                  np.log10(flux[mask_nl & mask_sep1 & mask_pho]), 1)
        corr_coefficient_none, p_value_none = pearsonr(np.log10(nl[mask_nl & mask_sep1 & mask_pho]),
                                                       np.log10(flux[mask_nl & mask_sep1 & mask_pho]))
        polynomial = np.poly1d(coefficients)
        x_fit = np.linspace(np.log10(nl[mask_nl & mask_sep1 & mask_pho].min()),
                            np.log10(nl[mask_nl & mask_sep1 & mask_pho].max()), 100)
        y_fit = polynomial(x_fit)
        g1.plot(10 ** x_fit, 10 ** y_fit, color=amap(3), linestyle='--', alpha=0.5, linewidth=2,
                label='r={:.2f}-Sep'.format(corr_coefficient_none))'''

        g2.scatter(E_total[ mask_pho&mask], flux[mask_pho&mask], color=cmap(1), marker='^',
                   facecolor='none', s=30)
        g2.scatter(E_total[mask_sep1 & mask_pho], flux[mask_sep1 & mask_pho], color=cmap(1), marker='^', s=30)

        '''coefficients = np.polyfit(np.log10(E_total[mask_pho & mask_sep1]),
                                  np.log10(flux[mask_pho & mask_sep1]), 1)
        corr_coefficient_none, p_value_none = pearsonr(np.log10(E_total[mask_pho & mask_sep1]),
                                                       np.log10(flux[mask_pho & mask_sep1]))
        polynomial = np.poly1d(coefficients)
        x_fit = np.linspace(np.log10(E_total[mask_pho & mask_sep1].min()),
                            np.log10(E_total[mask_pho & mask_sep1].max()), 100)
        y_fit = polynomial(x_fit)
        g2.plot(10 ** x_fit, 10 ** y_fit, color=amap(3), linestyle='--', alpha=0.5, linewidth=2,
                label='r={:.2f}-sep'.format(corr_coefficient_none))'''

        g3.scatter(flux_hed[mask & mask_pho], flux[mask & mask_pho], color=cmap(1), marker='^',
                   facecolor='none', s=30)
        g3.scatter(flux_hed[mask_sep1 & mask_pho&mask], flux[mask_sep1 & mask_pho&mask], color=cmap(1), marker='^', s=30)

        '''coefficients = np.polyfit(np.log10(flux_hed[mask_pho & mask_sep1]),
                                  np.log10(flux[mask_pho & mask_sep1]), 1)
        corr_coefficient_none, p_value_none = pearsonr(np.log10(flux_hed[mask_pho & mask_sep1]),
                                                       np.log10(flux[mask_pho & mask_sep1]))
        polynomial = np.poly1d(coefficients)
        x_fit = np.linspace(np.log10(flux_hed[mask_pho & mask_sep1].min()),
                            np.log10(flux_hed[mask_pho & mask_sep1].max()), 100)
        y_fit = polynomial(x_fit)
        g3.plot(10 ** x_fit, 10 ** y_fit, color=amap(3), linestyle='--', alpha=0.5, linewidth=2,
                label='r={:.2f}-sep'.format(corr_coefficient_none))'''



        g4.scatter(area_hed[mask & mask_pho], flux[mask & mask_pho], color=cmap(1), marker='^',
                   facecolor='none', s=30)
        g4.scatter(area_hed[mask & mask_pho&mask_sep1], flux[mask & mask_pho&mask_sep1], color=cmap(1), marker='^', s=30)

        '''coefficients = np.polyfit(np.log10(area_hed[mask_pho & mask_sep1]),
                                  np.log10(flux[mask_pho & mask_sep1]), 1)
        corr_coefficient_none, p_value_none = pearsonr(np.log10(area_hed[mask_pho & mask_sep1]),
                                                       np.log10(flux[mask_pho & mask_sep1]))
        polynomial = np.poly1d(coefficients)
        x_fit = np.linspace(np.log10(area_hed[mask_pho & mask_sep1].min()),
                            np.log10(area_hed[mask_pho & mask_sep1].max()), 100)
        y_fit = polynomial(x_fit)
        g4.plot(10 ** x_fit, 10 ** y_fit, color=amap(3), linestyle='--', alpha=0.5, linewidth=2,
                label='r={:.2f}-sep'.format(corr_coefficient_none))'''

        g5.scatter(abs(alp[mask & mask_pho]), flux[mask & mask_pho], color=cmap(1), marker='^',
                   facecolor='none', s=30)
        g5.scatter(abs(alp[mask & mask_pho&mask_sep1]), flux[mask & mask_pho&mask_sep1], color=cmap(1), marker='^', s=30)

        '''coefficients = np.polyfit(abs(alp[mask_pho & mask_sep1]),
                                  np.log10(flux[mask_pho & mask_sep1]), 1)
        corr_coefficient_none, p_value_none = pearsonr(abs(alp[mask_pho & mask_sep1]),
                                                       np.log10(flux[mask_pho & mask_sep1]))
        polynomial = np.poly1d(coefficients)
        x_fit = np.linspace(0,0.25
                            , 100)
        y_fit = polynomial(x_fit)
        g5.plot(x_fit, 10 ** y_fit, color=amap(3), linestyle='--', alpha=0.5, linewidth=2,
                label='r={:.2f}-sep'.format(corr_coefficient_none))'''

        g6.scatter(j_t[mask & mask_pho], flux[mask & mask_pho], color=cmap(1), marker='^',
                   facecolor='none', s=30)
        g6.scatter(j_t[mask_sep1 & mask_pho], flux[mask_sep1 & mask_pho], color=cmap(1), marker='^', s=30)

        '''coefficients = np.polyfit(np.log10(j_t[mask_pho & mask_sep1]),
                                  np.log10(flux[mask_pho & mask_sep1]), 1)
        corr_coefficient_none, p_value_none = pearsonr(np.log10(j_t[mask_pho & mask_sep1]),
                                                       np.log10(flux[mask_pho & mask_sep1]))
        polynomial = np.poly1d(coefficients)
        x_fit = np.linspace(np.log10(j_t[mask_pho & mask_sep1].min()),
                            np.log10(j_t[mask_pho & mask_sep1].max())
                            , 100)
        y_fit = polynomial(x_fit)
        g6.plot(10**x_fit, 10 ** y_fit, color=amap(3), linestyle='--', alpha=0.5, linewidth=2,
                label='r={:.2f}-sep'.format(corr_coefficient_none))'''
        g7.scatter(ratio[mask], flux[mask&mask_pho], color=cmap(1), marker='^',s=30,facecolor='none')
        g7.scatter(ratio[mask_sep1 ], flux[mask_sep1 &mask_pho], color=cmap(1), marker='^',s=30)
g1.set_xlabel('LPIL [Mm]',fontsize=8)
g1.set_ylabel('Flux [W/m^2]',fontsize=8)
g1.set_yscale('log')
g1.set_xscale('log')


g2.set_xlabel('E_total [erg]',fontsize=8)

g2.set_yscale('log')
g2.set_xscale('log')


g3.set_xlabel('Flux_HED [Mx]',fontsize=8)

g3.set_yscale('log')
g3.set_xscale('log')



g4.set_xlabel('Area_HED [cm^-2]',fontsize=8)

g4.set_yscale('log')
g4.set_xscale('log')


g5.set_xlabel('Alp_mean [Mm^-1]',fontsize=8)

g5.set_yscale('log')
g5.set_xlim(None,0.3)



g6.set_xlabel('J_t [G^-2 m^-1]',fontsize=8)
g6.set_yscale('log')
g6.set_xscale('log')

g7.set_xlabel('Alp / Unsigned AR flux [Mx^-1 Mm^-1]',fontsize=8)
g7.set_yscale('log')
g7.set_xscale('log')




plt.show()