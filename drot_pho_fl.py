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
bins = [0, 800, float('inf')]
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
eruptivity=df1['Eruptivity']

mask_pho =  ~np.isnan(E_total)
mask_cme =  ~np.isnan(cmespeed)
mask_sep = sep !=1
mask_sep1 = sep == 1
mask_fl= eruptivity =='E'
speedtype = pd.cut(cmespeed[mask_pho], bins=bins, labels=labels, right=False)

fig= plt.figure(figsize=(15,15))
ax1 = fig.add_subplot(3,3,1)
ax2 = fig.add_subplot(3,3,2)
ax3 = fig.add_subplot(3,3,3)
ax4 = fig.add_subplot(3,3,4)
ax5 = fig.add_subplot(3,3,5)
ax6 = fig.add_subplot(3,3,6)
ax7 = fig.add_subplot(3,3,7)
ax8 = fig.add_subplot(3,3,8)
ax9 = fig.add_subplot(3,3,9)


for type in eruptivity.unique():
    mask = eruptivity == type
    if type=='E':
      for type_speed in speedtype.unique():
          mask1 =speedtype == type_speed
          if type_speed == 1:
           ax1.scatter(E_total[mask_pho&mask&mask1&mask_sep],flux[mask_pho&mask&mask1&mask_sep],color=amap(7),marker='o',facecolor='none',s=30,label='CME<800 km/s')
           ax1.scatter(E_total[mask_pho&mask1&mask_sep1],flux[mask_pho&mask1&mask_sep1],color=cmap(1),marker='o',s=30)
           ax2.scatter(uj_mean[mask_pho & mask & mask1 & mask_sep], flux[mask_pho & mask & mask1 & mask_sep], color=amap(7), marker='o', facecolor='none', s=30, label='CME<800 km/s')
           ax2.scatter(uj_mean[mask_pho & mask1 & mask_sep1], flux[mask_pho & mask1 & mask_sep1], color=cmap(1),marker='o', s=30)
          elif type_speed == 2 :
           ax1.scatter(E_total[mask_pho&mask&mask1&mask_sep], flux[mask_pho&mask&mask1&mask_sep], color=amap(4), marker='^', facecolor='none', s=30,label='CME>800 km/s')
           ax1.scatter(E_total[mask_pho&mask1&mask_sep1], flux[mask_pho&mask1&mask_sep1], color=cmap(1), marker='^', s=30)
           ax2.scatter(uj_mean[mask_pho & mask & mask1 & mask_sep], flux[mask_pho & mask & mask1 & mask_sep],
                       color=amap(4), marker='^', facecolor='none', s=30, label='CME>800 km/s')
           ax2.scatter(uj_mean[mask_pho & mask1 & mask_sep1], flux[mask_pho & mask1 & mask_sep1], color=cmap(1),
                       marker='^', s=30)



      coefficients = np.polyfit(np.log10(E_total[mask_pho]),np.log10(flux[mask_pho]),  1)
      corr_coefficient,p_value=pearsonr(np.log10(flux[mask_pho]),np.log10(E_total[mask_pho]))
      polynomial = np.poly1d(coefficients)
      coefficients_sep = np.polyfit(np.log10(E_total[mask_pho&mask_sep1]),np.log10(flux[mask_pho&mask_sep1]),  1)
      corr_coefficient_sep, p_value_sep = pearsonr(np.log10(E_total[mask_pho&mask_sep1]), np.log10(flux[mask_pho&mask_sep1]))
      polynomial_sep = np.poly1d(coefficients_sep)
      x_fit = np.linspace(np.log10(E_total[mask_pho].min()), np.log10(E_total[mask_pho].max()), 100)
      y_fit = polynomial(x_fit)
      y_fit_sep= polynomial_sep(x_fit)
      ax1.plot(10**x_fit, 10**y_fit, color=amap(1), linestyle='solid',alpha=0.6,linewidth=0.5,label='r_eur={:.2f}'.format(corr_coefficient))

ax1.set_yscale('log')
ax1.set_xscale('log')
ax1.scatter([], [], color=amap(1), marker='s', label='SEP')


ax1.set_xlabel('E_TOTAL[erg cm^-1] ')
ax1.set_ylabel('Flare Peak Flux [W/m^2]')
ax1.legend(fontsize=8)


ax2.set_yscale('log')
ax2.set_xscale('log')

plt.show()