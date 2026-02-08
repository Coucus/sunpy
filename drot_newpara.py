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
bins = [0,700,float('inf')]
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

mask_pho =  ~np.isnan(E_total)
mask_cme =  ~np.isnan(cmespeed)
mask_sep = sep !=1
mask_sep1 = sep == 1


speedtype = pd.cut(cmespeed[mask_pho], bins=bins, labels=labels, right=False)




fig= plt.figure(figsize=(15,15))
ax1 = fig.add_subplot(3,3,1)
ax2 = fig.add_subplot(3,3,2)
ax3 = fig.add_subplot(3,3,3)
ax4 = fig.add_subplot(3,3,4)
ax5 = fig.add_subplot(3,3,5)
ax6 = fig.add_subplot(3,3,6)
ax7 = fig.add_subplot(3,3,7)

fig2 = plt.figure(figsize=(15,15))
a1= fig2.add_subplot(3,3,1)
a2= fig2.add_subplot(3,3,2)
a3= fig2.add_subplot(3,3,3)
a4= fig2.add_subplot(3,3,4)
a5= fig2.add_subplot(3,3,5)
a6= fig2.add_subplot(3,3,6)

fig3 = plt.figure(figsize=(15,15))
b1= fig3.add_subplot(3,3,1)
b2= fig3.add_subplot(3,3,2)
b3= fig3.add_subplot(3,3,3)
b4= fig3.add_subplot(3,3,4)
b5= fig3.add_subplot(3,3,5)


fig4 = plt.figure(figsize=(15,15))
c1= fig4.add_subplot(3,3,1)
c2= fig4.add_subplot(3,3,2)
c3= fig4.add_subplot(3,3,3)
c4= fig4.add_subplot(3,3,4)

fig5 = plt.figure(figsize=(15,15))
d1 = fig5.add_subplot(3,3,1)
d2 = fig5.add_subplot(3,3,2)
d3 = fig5.add_subplot(3,3,3)

fig6 = plt.figure(figsize=(15,15))
e1 = fig6.add_subplot(3,3,1)
e2 = fig6.add_subplot(3,3,2)

fig7 = plt.figure(figsize=(15,15))
f1 = fig7.add_subplot(3,3,1)

fig8 = plt.figure(figsize=(15,15))
g1= fig8.add_subplot(3,3,1)
g2= fig8.add_subplot(3,3,2)
g3= fig8.add_subplot(3,3,3)
g4= fig8.add_subplot(3,3,4)
g5= fig8.add_subplot(3,3,5)
g6= fig8.add_subplot(3,3,6)
g7= fig8.add_subplot(3,3,7)

for type in speedtype.unique():
    mask = speedtype == type
    if type ==1:
       g1.scatter(area_hed[mask_pho&mask],uj_mean[mask_pho&mask],color=amap(8),marker='o',facecolor='none',s=30,label='<800 km/s')
       g1.scatter(area_hed[mask & mask_sep1],uj_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       g2.scatter(flux_hed[mask_pho & mask], uj_mean[mask_pho & mask], color=amap(7), marker='o', facecolor='none',
                   s=30)
       g2.scatter(flux_hed[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       g3.scatter(shear[mask_pho & mask], uj_mean[mask_pho & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       g3.scatter(shear[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       g4.scatter(E_total[mask_pho & mask], uj_mean[mask_pho & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       g4.scatter(E_total[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       g5.scatter(uhc_mean[mask_pho & mask], uj_mean[mask_pho & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       g5.scatter(uhc_mean[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       g6.scatter(alp[mask_pho & mask], uj_mean[mask_pho & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       g6.scatter(alp[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       g7.scatter(nl[mask_pho & mask], uj_mean[mask_pho & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       g7.scatter(nl[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       '''coefficients = np.polyfit(np.log10(E_total[mask_pho&mask]), np.log10(area_hed[mask_pho&mask]), 1)
       corr_coefficient_none,p_value_none=pearsonr(np.log10(E_total[mask_pho&mask]),np.log10(area_hed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(E_total[mask_pho].min()), np.log10(E_total[mask_pho].max()), 100)
       y_fit = polynomial(x_fit)
       ax1.plot(10**x_fit, 10**y_fit, color=smap(1), linestyle='solid',alpha=1,linewidth=0.5,label='r={:.2f}-slow'.format(corr_coefficient_none))'''
    elif type ==2:
        g1.scatter(area_hed[mask_pho&mask],uj_mean[mask_pho & mask], color=amap(3), marker='^',s=30,
                    label='>800 km/s', facecolor='none')
        g1.scatter(area_hed[mask&mask_sep1],uj_mean[mask&mask_sep1],color=cmap(1),marker='^',s=30)
        g2.scatter(flux_hed[mask_pho & mask], uj_mean[mask_pho & mask], color=amap(3), marker='^', s=30, facecolor='none')
        g2.scatter(flux_hed[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        g3.scatter(shear[mask_pho & mask], uj_mean[mask_pho & mask], color=amap(3), marker='^', s=30, facecolor='none')
        g3.scatter(shear[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        g4.scatter(E_total[mask_pho & mask], uj_mean[mask_pho & mask], color=amap(3), marker='^', s=30, facecolor='none')
        g4.scatter(E_total[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        g5.scatter(uhc_mean[mask_pho & mask], uj_mean[mask_pho & mask], color=amap(3), marker='^', s=30, facecolor='none')
        g5.scatter(uhc_mean[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        g6.scatter(alp[mask_pho & mask], uj_mean[mask_pho & mask], color=amap(3), marker='^', s=30, facecolor='none')
        g6.scatter(alp[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        g7.scatter(nl[mask_pho & mask], uj_mean[mask_pho & mask], color=amap(3), marker='^', s=30, facecolor='none')
        g7.scatter(nl[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        '''coefficients = np.polyfit(np.log10(E_total[mask_pho&mask]), np.log10(area_hed[mask_pho&mask]), 1)
        corr_coefficient_halo, p_value_halo = pearsonr(np.log10(E_total[mask_pho&mask]), np.log10(area_hed[mask_pho&mask]))
        polynomial = np.poly1d(coefficients)
        y_fit = polynomial(x_fit)
        ax1.plot(10**x_fit, 10 ** y_fit, color=smap(5), linestyle='solid', alpha=1, linewidth=0.5,
                 label='r={:.2f}-fast'.format(corr_coefficient_halo))'''


g1.set_xlabel('Area_HED (cm^-2)')
g1.set_ylabel('uj_mean (mA m^-2)')
g1.set_yscale('log')
g1.set_ylim(10**(-2.25),10**(-1.75))
g1.set_yticks([10**(-2.1), 10**(-2.0), 10**(-1.9)])
g1.set_yticklabels(['-2.1', '-1.9', '-1.7'])
g1.set_xscale('log')

g2.set_yscale('log')
g2.set_xscale('log')
g2.set_xlabel('Flux_HED (cm^-2)')

g3.set_yscale('log')
g3.set_xlabel('Shear')


g4.set_yscale('log')
g4.set_xscale('log')
g4.set_xlabel('E-total (erg)')

g5.set_yscale('log')
g5.set_xscale('log')
g5.set_xlabel('UHC_mean (mA m^-2)')

g6.set_yscale('log')
g6.set_xlim(-0.2,0.2)
g6.set_xlabel('Alp')

g7.set_yscale('log')
g7.set_xscale('log')
g7.set_xlabel('Nl')



for type in speedtype.unique():
    mask = speedtype == type
    if type ==1:
       ax1.scatter(area_hed[mask_pho&mask],E_total[mask_pho&mask],color=amap(8),marker='o',facecolor='none',s=30,label='<800 km/s')
       ax1.scatter(area_hed[mask & mask_sep1],E_total[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       ax2.scatter(flux_hed[mask_pho & mask], E_total[mask_pho & mask], color=amap(7), marker='o', facecolor='none',
                   s=30)
       ax2.scatter(flux_hed[mask & mask_sep1], E_total[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       ax3.scatter(shear[mask_pho & mask], E_total[mask_pho & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       ax3.scatter(shear[mask & mask_sep1], E_total[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       ax4.scatter(uj_mean[mask_pho & mask], E_total[mask_pho & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       ax4.scatter(uj_mean[mask & mask_sep1], E_total[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       ax5.scatter(uhc_mean[mask_pho & mask], E_total[mask_pho & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       ax5.scatter(uhc_mean[mask & mask_sep1], E_total[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       ax6.scatter(alp[mask_pho & mask], E_total[mask_pho & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       ax6.scatter(alp[mask & mask_sep1], E_total[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       ax7.scatter(nl[mask_pho & mask], E_total[mask_pho & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       ax7.scatter(nl[mask & mask_sep1], E_total[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       '''coefficients = np.polyfit(np.log10(E_total[mask_pho&mask]), np.log10(area_hed[mask_pho&mask]), 1)
       corr_coefficient_none,p_value_none=pearsonr(np.log10(E_total[mask_pho&mask]),np.log10(area_hed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(E_total[mask_pho].min()), np.log10(E_total[mask_pho].max()), 100)
       y_fit = polynomial(x_fit)
       ax1.plot(10**x_fit, 10**y_fit, color=smap(1), linestyle='solid',alpha=1,linewidth=0.5,label='r={:.2f}-slow'.format(corr_coefficient_none))'''
    elif type ==2:
        ax1.scatter(area_hed[mask_pho&mask],E_total[mask_pho & mask], color=amap(3), marker='^',s=30,
                    label='>800 km/s', facecolor='none')
        ax1.scatter(area_hed[mask&mask_sep1],E_total[mask&mask_sep1],color=cmap(1),marker='^',s=30)
        ax2.scatter(flux_hed[mask_pho & mask], E_total[mask_pho & mask], color=amap(3), marker='^', s=30, facecolor='none')
        ax2.scatter(flux_hed[mask & mask_sep1], E_total[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        ax3.scatter(shear[mask_pho & mask], E_total[mask_pho & mask], color=amap(3), marker='^', s=30, facecolor='none')
        ax3.scatter(shear[mask & mask_sep1], E_total[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        ax4.scatter(uj_mean[mask_pho & mask], E_total[mask_pho & mask], color=amap(3), marker='^', s=30, facecolor='none')
        ax4.scatter(uj_mean[mask & mask_sep1], E_total[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        ax5.scatter(uhc_mean[mask_pho & mask], E_total[mask_pho & mask], color=amap(3), marker='^', s=30, facecolor='none')
        ax5.scatter(uhc_mean[mask & mask_sep1], E_total[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        ax6.scatter(alp[mask_pho & mask], E_total[mask_pho & mask], color=amap(3), marker='^', s=30, facecolor='none')
        ax6.scatter(alp[mask & mask_sep1], E_total[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        ax7.scatter(nl[mask_pho & mask], E_total[mask_pho & mask], color=amap(3), marker='^', s=30, facecolor='none')
        ax7.scatter(nl[mask & mask_sep1], E_total[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        '''coefficients = np.polyfit(np.log10(E_total[mask_pho&mask]), np.log10(area_hed[mask_pho&mask]), 1)
        corr_coefficient_halo, p_value_halo = pearsonr(np.log10(E_total[mask_pho&mask]), np.log10(area_hed[mask_pho&mask]))
        polynomial = np.poly1d(coefficients)
        y_fit = polynomial(x_fit)
        ax1.plot(10**x_fit, 10 ** y_fit, color=smap(5), linestyle='solid', alpha=1, linewidth=0.5,
                 label='r={:.2f}-fast'.format(corr_coefficient_halo))'''
for type in speedtype.unique():
    mask = speedtype == type
    if type ==1:
       a1.scatter(flux_hed[mask_pho&mask],area_hed[mask_pho&mask],color=amap(8),marker='o',facecolor='none',s=30,label='<800 km/s')
       a1.scatter(flux_hed[mask & mask_sep1],area_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       a2.scatter(shear[mask_pho & mask], area_hed[mask_pho & mask], color=amap(8), marker='o', facecolor='none',
                  s=30)
       a2.scatter(shear[mask & mask_sep1], area_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       a3.scatter(uj_mean[mask_pho & mask], area_hed[mask_pho & mask], color=amap(8), marker='o', facecolor='none',
                  s=30)
       a3.scatter(uj_mean[mask & mask_sep1], area_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       a4.scatter(uhc_mean[mask_pho & mask], area_hed[mask_pho & mask], color=amap(8), marker='o', facecolor='none',
                  s=30)
       a4.scatter(uhc_mean[mask & mask_sep1], area_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       a5.scatter(alp[mask_pho & mask], area_hed[mask_pho & mask], color=amap(8), marker='o', facecolor='none',
                  s=30)
       a5.scatter(alp[mask & mask_sep1], area_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       a6.scatter(nl[mask_pho & mask], area_hed[mask_pho & mask], color=amap(8), marker='o', facecolor='none',
                  s=30)
       a6.scatter(nl[mask & mask_sep1], area_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
    elif type ==2:
        a1.scatter(flux_hed[mask_pho&mask],area_hed[mask_pho & mask], color=amap(3), marker='^',s=30,
                    label='>800 km/s',facecolor='none',)
        a1.scatter(flux_hed[mask&mask_sep1],area_hed[mask&mask_sep1],color=cmap(1),marker='^',s=30)
        a2.scatter(shear[mask_pho & mask], area_hed[mask_pho & mask], color=amap(3), marker='^', s=30,facecolor='none')
        a2.scatter(shear[mask & mask_sep1], area_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        a3.scatter(uj_mean[mask_pho & mask], area_hed[mask_pho & mask], color=amap(3), marker='^', s=30, facecolor='none')
        a3.scatter(uj_mean[mask & mask_sep1], area_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        a4.scatter(uhc_mean[mask_pho & mask], area_hed[mask_pho & mask], color=amap(3), marker='^', s=30,
                   facecolor='none')
        a4.scatter(uhc_mean[mask & mask_sep1], area_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        a5.scatter(alp[mask_pho & mask], area_hed[mask_pho & mask], color=amap(3), marker='^', s=30,
                   facecolor='none')
        a5.scatter(alp[mask & mask_sep1], area_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        a6.scatter(nl[mask_pho & mask], area_hed[mask_pho & mask], color=amap(3), marker='^', s=30,
                   facecolor='none')
        a6.scatter(nl[mask & mask_sep1], area_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)


for type in speedtype.unique():
    mask = speedtype == type
    if type ==1:
       b1.scatter(shear[mask_pho&mask],flux_hed[mask_pho&mask],color=amap(8),marker='o',facecolor='none',s=30,label='<800 km/s')
       b1.scatter(shear[mask & mask_sep1], flux_hed[mask & mask_sep1],color=cmap(1), marker='o', s=30)
       b2.scatter(uj_mean[mask_pho & mask], flux_hed[mask_pho & mask], color=amap(8), marker='o', facecolor='none', s=30)
       b2.scatter(uj_mean[mask & mask_sep1], flux_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       b3.scatter(uhc_mean[mask_pho & mask], flux_hed[mask_pho & mask], color=amap(8), marker='o', facecolor='none',
                  s=30)
       b3.scatter(uhc_mean[mask & mask_sep1], flux_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       b4.scatter(alp[mask_pho & mask], flux_hed[mask_pho & mask], color=amap(8), marker='o', facecolor='none',
                  s=30)
       b4.scatter(alp[mask & mask_sep1], flux_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       b5.scatter(nl[mask_pho & mask], flux_hed[mask_pho & mask], color=amap(8), marker='o', facecolor='none',
                  s=30)
       b5.scatter(nl[mask & mask_sep1], flux_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
    elif type ==2:
        b1.scatter(shear[mask_pho & mask], flux_hed[mask_pho & mask], color=amap(3), marker='^', facecolor='none', s=30,
                   label='<800 km/s')
        b1.scatter(shear[mask & mask_sep1], flux_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        b2.scatter(uj_mean[mask_pho & mask], flux_hed[mask_pho & mask], color=amap(3), marker='^', facecolor='none',
                   s=30)
        b2.scatter(uj_mean[mask & mask_sep1], flux_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        b3.scatter(uhc_mean[mask_pho & mask], flux_hed[mask_pho & mask], color=amap(3), marker='^', facecolor='none',
                   s=30)
        b3.scatter(uhc_mean[mask & mask_sep1], flux_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        b4.scatter(alp[mask_pho & mask], flux_hed[mask_pho & mask], color=amap(3), marker='^', facecolor='none',
                   s=30)
        b4.scatter(alp[mask & mask_sep1], flux_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        b5.scatter(nl[mask_pho & mask], flux_hed[mask_pho & mask], color=amap(3), marker='^', facecolor='none',
                   s=30)
        b5.scatter(nl[mask & mask_sep1], flux_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)


for type in speedtype.unique():
    mask = speedtype == type
    if type ==1:
       c1.scatter(uj_mean[mask_pho&mask],shear[mask_pho&mask],color=amap(8),marker='o',facecolor='none',s=30,label='<800 km/s')
       c1.scatter(uj_mean[mask & mask_sep1],shear[mask & mask_sep1],color=cmap(1), marker='o', s=30)
       c2.scatter(uhc_mean[mask_pho & mask], shear[mask_pho & mask], color=amap(8), marker='o', facecolor='none', s=30)
       c2.scatter(uhc_mean[mask & mask_sep1], shear[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       c3.scatter(alp[mask_pho & mask], shear[mask_pho & mask], color=amap(8), marker='o', facecolor='none',
                  s=30)
       c3.scatter(alp[mask & mask_sep1], shear[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       c4.scatter(nl[mask_pho & mask], shear[mask_pho & mask], color=amap(8), marker='o', facecolor='none',
                  s=30)
       c4.scatter(nl[mask & mask_sep1], shear[mask & mask_sep1], color=cmap(1), marker='o', s=30)

    elif type ==2:
        c1.scatter(uj_mean[mask_pho&mask],shear[mask_pho&mask], color=amap(3), marker='^', facecolor='none', s=30,
                   label='<800 km/s')
        c1.scatter(uj_mean[mask & mask_sep1],shear[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        c2.scatter(uhc_mean[mask_pho & mask], shear[mask_pho & mask], color=amap(3), marker='^', facecolor='none',
                   s=30)
        c2.scatter(uhc_mean[mask & mask_sep1], shear[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        c3.scatter(alp[mask_pho & mask], shear[mask_pho & mask], color=amap(3), marker='^', facecolor='none',
                   s=30)
        c3.scatter(alp[mask & mask_sep1], shear[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        c4.scatter(nl[mask_pho & mask], shear[mask_pho & mask], color=amap(3), marker='^', facecolor='none',
                   s=30)
        c4.scatter(nl[mask & mask_sep1], shear[mask & mask_sep1], color=cmap(1), marker='^', s=30)

for type in speedtype.unique():
    mask = speedtype == type
    if type ==1:
       d1.scatter(uhc_mean[mask_pho&mask],uj_mean[mask_pho&mask],color=amap(8),marker='o',facecolor='none',s=30,label='<800 km/s')
       d1.scatter(uhc_mean[mask & mask_sep1],uj_mean[mask & mask_sep1],color=cmap(1), marker='o', s=30)
       d2.scatter(alp[mask_pho & mask], uj_mean[mask_pho & mask], color=amap(8), marker='o', facecolor='none', s=30)
       d2.scatter(alp[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       d3.scatter(nl[mask_pho & mask], uj_mean[mask_pho & mask], color=amap(8), marker='o', facecolor='none',
                  s=30)
       d3.scatter(nl[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)


    elif type ==2:
        d1.scatter(uhc_mean[mask_pho&mask],uj_mean[mask_pho&mask], color=amap(3), marker='^', facecolor='none', s=30,
                   label='<800 km/s')
        d1.scatter(uhc_mean[mask & mask_sep1],uj_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        d2.scatter(alp[mask_pho & mask], uj_mean[mask_pho & mask], color=amap(3), marker='^', facecolor='none',
                   s=30)
        d2.scatter(alp[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        d3.scatter(nl[mask_pho & mask], uj_mean[mask_pho & mask], color=amap(3), marker='^', facecolor='none',
                   s=30)
        d3.scatter(nl[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)


for type in speedtype.unique():
    mask = speedtype == type
    if type ==1:
       e1.scatter(alp[mask_pho&mask],uhc_mean[mask_pho&mask],color=amap(8),marker='o',facecolor='none',s=30,label='<800 km/s')
       e1.scatter(alp[mask & mask_sep1],uhc_mean[mask & mask_sep1],color=cmap(1), marker='o', s=30)
       e2.scatter(nl[mask_pho & mask], uhc_mean[mask_pho & mask], color=amap(8), marker='o', facecolor='none', s=30)
       e2.scatter(nl[mask & mask_sep1], uhc_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)



    elif type ==2:
        e1.scatter(alp[mask_pho&mask],uhc_mean[mask_pho&mask], color=amap(3), marker='^', facecolor='none', s=30,
                   label='<800 km/s')
        e1.scatter(alp[mask & mask_sep1],uhc_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        e2.scatter(nl[mask_pho & mask], uhc_mean[mask_pho & mask], color=amap(3), marker='^', facecolor='none',
                   s=30)
        e2.scatter(nl[mask & mask_sep1], uhc_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)


for type in speedtype.unique():
    mask = speedtype == type
    if type ==1:
       f1.scatter(alp[mask_pho&mask],nl[mask_pho&mask],color=amap(8),marker='o',facecolor='none',s=30,label='<800 km/s')
       f1.scatter(alp[mask & mask_sep1],nl[mask & mask_sep1],color=cmap(1), marker='o', s=30)




    elif type ==2:
        f1.scatter(alp[mask_pho&mask],nl[mask_pho&mask], color=amap(3), marker='^', facecolor='none', s=30,
                   label='<800 km/s')
        f1.scatter(alp[mask & mask_sep1],nl[mask & mask_sep1], color=cmap(1), marker='^', s=30)





ax1.scatter([],[],marker='s',color=cmap(1),label='SEP')
ax1.set_xscale('log')
ax1.set_yscale('log')
ax1.set_ylabel('E_TOTAL[erg cm^-1] ')
ax1.set_xlabel('Area_HED [cm^2]')
ax1.legend(fontsize=8)

ax2.set_xscale('log')
ax2.set_yscale('log')
ax2.set_xlabel('Flux_HED [cm^2]')

ax3.set_yscale('log')
ax3.set_xlabel('Shear Angle [Deg]')

ax4.set_yscale('log')
ax4.set_xlabel('UJ_mean [mA m^-2]')


ax5.set_yscale('log')
ax5.set_xscale('log')
ax5.set_xlabel('Uhc_mean [G^2 m^-1]')


ax6.set_yscale('log')
ax6.set_xlim(-0.2,0.2)
ax6.set_xlabel('alp_mean [Mm^-1]')

ax7.set_yscale('log')
ax7.set_xscale('log')
ax7.set_xlabel('LPIL [Mm]')

a1.scatter([],[],marker='s',color=cmap(1),label='SEP')
a1.set_xscale('log')
a1.set_yscale('log')
a1.set_xlabel('Flux_HED[Mx] ')
a1.set_ylabel('Area_HED [cm^2]')
a1.legend(fontsize=8)

a2.set_yscale('log')
a2.set_xlabel('Shear Angle [Deg] ')
a2.set_ylabel('Area_HED [cm^2]')

a3.set_yscale('log')
a3.set_xscale('log')
a3.set_xlabel('Uj_mean [mA m^-2] ')
a3.set_ylabel('Area_HED [cm^2]')

a4.set_yscale('log')
a4.set_xscale('log')
a4.set_xlabel('uhc_mean [G^2 m^-1] ')
a4.set_ylabel('Area_HED [cm^2]')

a5.set_yscale('log')
a5.set_xlim(-0.2,0.2)
a5.set_xlabel('alp_mean [Mm^-1] ')
a5.set_ylabel('Area_HED [cm^2]')

a6.set_yscale('log')
a6.set_xscale('log')
a6.set_xlabel('LPIL [Mm] ')
a6.set_ylabel('Area_HED [cm^2]')


b1.set_yscale('log')
b1.set_xlabel('shear angel [Deg] ')
b1.set_ylabel('Flux_HED [Mx]')

b2.set_yscale('log')
b2.set_xscale('log')
b2.set_xlabel('uj_mean [Deg] ')

b3.set_yscale('log')
b3.set_xscale('log')
b3.set_xlabel('uhc_mean [Deg] ')

b4.set_yscale('log')
b4.set_xlim(-0.2,0.2)
b4.set_xlabel('alp_mean [Mm^-1] ')

b5.set_yscale('log')
b5.set_xscale('log')
b5.set_xlabel('LPIL [Mm] ')

c1.set_xscale('log')
c1.set_xlabel('Uj_mean [mA m^-2] ')
c1.set_ylabel('Shear angle [Deg] ')

c2.set_xscale('log')
c2.set_xlabel('Uhc_mean [G^2 m^-1] ')

c3.set_xlim(-0.2,0.2)
c3.set_xlabel('alp_mean [Mm^-1] ')

c4.set_xscale('log')
c4.set_xlabel('LPIL [Mm] ')

d1.set_xscale('log')
d1.set_yscale('log')
d1.set_xlabel('uhc_mean [mA m^-2] ')
d1.set_ylabel('Uj_mean [G^2 m^-1] ')

d2.set_yscale('log')
d2.set_xlim(-0.2,0.2)
d2.set_xlabel('alp_mean [Mm^-1] ')

d3.set_yscale('log')
d3.set_xscale('log')
d3.set_xlabel('LPIL [Mm] ')


e1.set_yscale('log')
e1.set_xlim(-0.2,0.2)
e1.set_xlabel('alp_mean [Mm^-1] ')
e1.set_ylabel('uhc_mean [G^2 m^-1] ')

e2.set_xscale('log')
e2.set_yscale('log')
e2.set_xlabel('LPIL [Mm] ')

f1.set_yscale('log')
f1.set_xlabel('alp_mean [Mm^-1] ')
f1.set_ylabel('LPIL [Mm] ')
f1.set_xlim(-0.2,0.2)
plt.show()