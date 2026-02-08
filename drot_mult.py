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
bins = [0,800,float('inf')]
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

mask_pho =  ~np.isnan(E_total)
mask_cme =  ~np.isnan(T)
mask_sep = sep !=1
mask_sep1 = sep == 1


speedtype = pd.cut(cmespeed[mask_cme], bins=bins, labels=labels, right=False)




fig1 = plt.figure(figsize=(15,15))
g1= fig1.add_subplot(4,3,1)
g2= fig1.add_subplot(4,3,2)
g3= fig1.add_subplot(4,3,3)
g4= fig1.add_subplot(4,3,4)
g5= fig1.add_subplot(4,3,5)
g6= fig1.add_subplot(4,3,6)
g7= fig1.add_subplot(4,3,7)
g8= fig1.add_subplot(4,3,8)
g9= fig1.add_subplot(4,3,9)
g10 = fig1.add_subplot(4,3,10)

fig2 = plt.figure(figsize=(15,15))
a1 = fig2.add_subplot(4,3,1)
a2 = fig2.add_subplot(4,3,2)
a3= fig2.add_subplot(4,3,3)
a4= fig2.add_subplot(4,3,4)
a5= fig2.add_subplot(4,3,5)
a6= fig2.add_subplot(4,3,6)
a7 = fig2.add_subplot(4,3,7)
a8 = fig2.add_subplot(4,3,8)
a9= fig2.add_subplot(4,3,9)
a10 = fig2.add_subplot(4,3,10)

fig3 = plt.figure(figsize=(15,15))
b1 = fig3.add_subplot(4,3,1)
b2 = fig3.add_subplot(4,3,2)
b3= fig3.add_subplot(4,3,3)
b4= fig3.add_subplot(4,3,4)
b5= fig3.add_subplot(4,3,5)
b6= fig3.add_subplot(4,3,6)
b7 = fig3.add_subplot(4,3,7)
b8 = fig3.add_subplot(4,3,8)
b9= fig3.add_subplot(4,3,9)
b10 = fig3.add_subplot(4,3,10)

fig4 = plt.figure(figsize=(15,15))
c1 = fig4.add_subplot(4,3,1)
c2 = fig4.add_subplot(4,3,2)
c3= fig4.add_subplot(4,3,3)
c4= fig4.add_subplot(4,3,4)
c5= fig4.add_subplot(4,3,5)
c6= fig4.add_subplot(4,3,6)
c7= fig4.add_subplot(4,3,7)
c8= fig4.add_subplot(4,3,8)
c9= fig4.add_subplot(4,3,9)
c10 = fig4.add_subplot(4,3,10)

fig5 = plt.figure(figsize=(15,15))
d1 = fig5.add_subplot(4,3,1)
d2 = fig5.add_subplot(4,3,2)
d3 = fig5.add_subplot(4,3,3)
d4 = fig5.add_subplot(4,3,4)
d5 = fig5.add_subplot(4,3,5)
d6 = fig5.add_subplot(4,3,6)
d7 = fig5.add_subplot(4,3,7)
d8 = fig5.add_subplot(4,3,8)
d9 = fig5.add_subplot(4,3,9)
d10 = fig5.add_subplot(4,3,10)

fig6 = plt.figure(figsize=(15,15))
e1 = fig6.add_subplot(4,3,1)
e2 = fig6.add_subplot(4,3,2)
e3 = fig6.add_subplot(4,3,3)
e4 = fig6.add_subplot(4,3,4)
e5 = fig6.add_subplot(4,3,5)
e6 = fig6.add_subplot(4,3,6)
e7 = fig6.add_subplot(4,3,7)
e8 = fig6.add_subplot(4,3,8)
e9 = fig6.add_subplot(4,3,9)
e10 = fig6.add_subplot(4,3,10)

fig7 = plt.figure(figsize=(15,15))
f1 = fig7.add_subplot(4,3,1)
f2 = fig7.add_subplot(4,3,2)
f3 = fig7.add_subplot(4,3,3)
f4 = fig7.add_subplot(4,3,4)
f5 = fig7.add_subplot(4,3,5)
f6 = fig7.add_subplot(4,3,6)
f7 = fig7.add_subplot(4,3,7)
f8 = fig7.add_subplot(4,3,8)
f9 = fig7.add_subplot(4,3,9)
f10 = fig7.add_subplot(4,3,10)

fig8 = plt.figure(figsize=(15,15))
h1 = fig8.add_subplot(4,3,1)
h2 = fig8.add_subplot(4,3,2)
h3 = fig8.add_subplot(4,3,3)
h4 = fig8.add_subplot(4,3,4)
h5 = fig8.add_subplot(4,3,5)
h6 = fig8.add_subplot(4,3,6)
h7 = fig8.add_subplot(4,3,7)
h8 = fig8.add_subplot(4,3,8)
h9 = fig8.add_subplot(4,3,9)
h10 = fig8.add_subplot(4,3,10)

fig9 = plt.figure(figsize=(15,15))
i1 = fig9.add_subplot(4,3,1)
i2 = fig9.add_subplot(4,3,2)
i3 = fig9.add_subplot(4,3,3)
i4 = fig9.add_subplot(4,3,4)
i5 = fig9.add_subplot(4,3,5)
i6 = fig9.add_subplot(4,3,6)
i7 = fig9.add_subplot(4,3,7)
i8 = fig9.add_subplot(4,3,8)
i9 = fig9.add_subplot(4,3,9)
i10 = fig9.add_subplot(4,3,10)

fig10 = plt.figure(figsize=(15,15))
k1 = fig10.add_subplot(4,3,1)
k2 = fig10.add_subplot(4,3,2)
k3 = fig10.add_subplot(4,3,3)
k4 = fig10.add_subplot(4,3,4)
k5 = fig10.add_subplot(4,3,5)
k6 = fig10.add_subplot(4,3,6)
k7 = fig10.add_subplot(4,3,7)
k8 = fig10.add_subplot(4,3,8)
k9 = fig10.add_subplot(4,3,9)
k10 = fig10.add_subplot(4,3,10)

fig11 = plt.figure(figsize=(15,15))
l1 = fig11.add_subplot(4,3,1)
l2 = fig11.add_subplot(4,3,2)
l3 = fig11.add_subplot(4,3,3)
l4 = fig11.add_subplot(4,3,4)
l5 = fig11.add_subplot(4,3,5)
l6 = fig11.add_subplot(4,3,6)
l7 = fig11.add_subplot(4,3,7)
l8 = fig11.add_subplot(4,3,8)
l9 = fig11.add_subplot(4,3,9)
l10 = fig11.add_subplot(4,3,10)


for type in speedtype.unique():
    mask = speedtype == type
    if type ==1:
       g1.scatter(T[mask_cme&mask],E_total[mask_cme&mask],color=amap(8),marker='o',facecolor='none',s=30,label='<800 km/s')
       g1.set_yscale('log')
       g1.set_ylabel('E_TOTAL[erg cm^-1] ')
       g1.set_xlabel('Peak temperature [MK]')
       g1.scatter(T[mask & mask_sep1],E_total[mask & mask_sep1], color=cmap(1), marker='o', s=30)

       g2.scatter(EM[mask_cme & mask], E_total[mask_cme & mask], color=amap(7), marker='o', facecolor='none',s=30)
       g2.set_yscale('log')
       g2.set_xscale('log')
       g2.set_xlabel('EM [1e48 cm-3]')
       g2.scatter(EM[mask & mask_sep1], E_total[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       g3.scatter(dur[mask_cme & mask]/60, E_total[mask_cme & mask], color=amap(8), marker='o', facecolor='none',s=30)
       g3.set_yscale('log')
       g3.set_xlabel('GOES duration [min]')
       g3.scatter(dur[mask & mask_sep1]/60, E_total[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       g4.scatter(Unsigned[mask_cme & mask], E_total[mask_cme & mask], color=amap(8), marker='o', facecolor='none',s=30)
       g4.set_yscale('log')
       g4.set_xscale('log')
       g4.set_xlabel('Unsigned AR flux [Mx]')
       g4.scatter(Unsigned[mask & mask_sep1], E_total[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       g5.scatter(recflux[mask_cme & mask], E_total[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       g5.set_yscale('log')
       g5.set_xscale('log')
       g5.set_xlabel('Reconnection flux [Mx]')
       g5.scatter(recflux[mask & mask_sep1], E_total[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       g6.scatter(recrate[mask_cme & mask], E_total[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       g6.set_yscale('log')
       g6.set_xscale('log')
       g6.set_xlabel('Reconnection flux rate [Mx/s]')
       g6.scatter(recrate[mask & mask_sep1], E_total[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       g7.scatter(ARarea[mask_cme & mask], E_total[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       g7.set_yscale('log')
       g7.set_xscale('log')
       g7.set_xlabel('AR area [cm^2]')
       g7.scatter(ARarea[mask & mask_sep1], E_total[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       g8.scatter(Rbarea[mask_cme & mask], E_total[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                  s=30)
       g8.set_yscale('log')
       g8.set_xscale('log')
       g8.set_xlabel('Ribbon area [cm^2]')
       g8.scatter(Rbarea[mask & mask_sep1], E_total[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       g9.scatter(fluxratio[mask_cme & mask], E_total[mask_cme & mask], color=amap(8), marker='o', s=30,facecolor='none',)
       g9.set_yscale('log')
       g9.scatter(fluxratio[mask & mask_sep1], E_total[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       g9.set_xlabel('Flux: ratio [%]')
       g10.scatter(arearatio[mask_cme & mask], E_total[mask_cme & mask], color=amap(8), marker='o', s=30,
                  facecolor='none', )
       g10.set_yscale('log')
       g10.set_xlabel('Area: ratio [%]')
       g10.scatter(arearatio[mask & mask_sep1], E_total[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       '''coefficients = np.polyfit(np.log10(E_total[mask_pho&mask]), np.log10(area_hed[mask_pho&mask]), 1)
       corr_coefficient_none,p_value_none=pearsonr(np.log10(E_total[mask_pho&mask]),np.log10(area_hed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(E_total[mask_pho].min()), np.log10(E_total[mask_pho].max()), 100)
       y_fit = polynomial(x_fit)
       ax1.plot(10**x_fit, 10**y_fit, color=smap(1), linestyle='solid',alpha=1,linewidth=0.5,label='r={:.2f}-slow'.format(corr_coefficient_none))'''
    elif type ==2:
        g1.scatter(T[mask_cme&mask],E_total[mask_cme & mask], color=amap(3), marker='^',s=30,
                    label='>800 km/s', facecolor='none')
        g1.scatter(T[mask&mask_sep1],E_total[mask&mask_sep1],color=cmap(1),marker='^',s=30)
        g2.scatter(EM[mask_cme & mask], E_total[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')
        g2.scatter(EM[mask & mask_sep1], E_total[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        g3.scatter(dur[mask_cme & mask]/60, E_total[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')
        g3.scatter(dur[mask & mask_sep1]/60, E_total[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        g4.scatter(Unsigned[mask_cme & mask], E_total[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        g4.scatter(Unsigned[mask & mask_sep1],E_total[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        g5.scatter(recflux[mask_cme & mask], E_total[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        g5.scatter(recflux[mask & mask_sep1], E_total[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        g6.scatter(recrate[mask_cme & mask], E_total[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        g6.scatter(recrate[mask & mask_sep1], E_total[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        g7.scatter(ARarea[mask_cme & mask], E_total[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        g7.scatter(ARarea[mask & mask_sep1], E_total[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        g8.scatter(Rbarea[mask_cme & mask], E_total[mask_cme & mask], color=amap(3), marker='^', facecolor='none',s=30)


        g8.scatter(Rbarea[mask & mask_sep1], E_total[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        g9.scatter(fluxratio[mask_cme & mask], E_total[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        g9.scatter(fluxratio[mask & mask_sep1], E_total[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        g10.scatter(arearatio[mask_cme & mask], E_total[mask_cme & mask], color=amap(3), marker='^', s=30,
                   facecolor='none')

        g10.scatter(arearatio[mask & mask_sep1], E_total[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        '''coefficients = np.polyfit(np.log10(E_total[mask_pho&mask]), np.log10(area_hed[mask_pho&mask]), 1)
        corr_coefficient_halo, p_value_halo = pearsonr(np.log10(E_total[mask_pho&mask]), np.log10(area_hed[mask_pho&mask]))
        polynomial = np.poly1d(coefficients)
        y_fit = polynomial(x_fit)
        ax1.plot(10**x_fit, 10 ** y_fit, color=smap(5), linestyle='solid', alpha=1, linewidth=0.5,
                 label='r={:.2f}-fast'.format(corr_coefficient_halo))'''


for type in speedtype.unique():
    mask = speedtype == type
    if type ==1:
       a1.scatter(T[mask_cme&mask],area_hed[mask_cme&mask],color=amap(8),marker='o',facecolor='none',s=30,label='<800 km/s')
       a1.set_yscale('log')
       a1.set_ylabel('E_TOTAL[erg cm^-1] ')
       a1.set_xlabel('Peak temperature [MK]')
       a1.scatter(T[mask & mask_sep1],area_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)

       a2.scatter(EM[mask_cme & mask], area_hed[mask_cme & mask], color=amap(7), marker='o', facecolor='none',s=30)
       a2.set_yscale('log')
       a2.set_xscale('log')
       a2.set_xlabel('EM [1e48 cm-3]')
       a2.scatter(EM[mask & mask_sep1], area_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       a3.scatter(dur[mask_cme & mask] / 60, area_hed[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                  s=30)
       a3.set_yscale('log')
       a3.set_xlabel('aOES duration [min]')
       a3.scatter(dur[mask & mask_sep1] / 60, area_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       a4.scatter(Unsigned[mask_cme & mask], area_hed[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                  s=30)
       a4.set_yscale('log')
       a4.set_xscale('log')
       a4.set_xlabel('Unsianed AR flux [Mx]')
       a4.scatter(Unsigned[mask & mask_sep1], area_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       a5.scatter(recflux[mask_cme & mask], area_hed[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                  s=30)
       a5.set_yscale('log')
       a5.set_xscale('log')
       a5.set_xlabel('Reconnection flux [Mx]')
       a5.scatter(recflux[mask & mask_sep1],area_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       a6.scatter(recrate[mask_cme & mask], area_hed[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                  s=30)
       a6.set_yscale('log')
       a6.set_xscale('log')
       a6.set_xlabel('Reconnection flux rate [Mx/s]')
       a6.scatter(recrate[mask & mask_sep1], area_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       a7.scatter(ARarea[mask_cme & mask], area_hed[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                  s=30)
       a7.set_yscale('log')
       a7.set_xscale('log')
       a7.set_xlabel('AR area [cm^2]')
       a7.scatter(ARarea[mask & mask_sep1],area_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       a8.scatter(Rbarea[mask_cme & mask], area_hed[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                  s=30)
       a8.set_yscale('log')
       a8.set_xscale('log')
       a8.set_xlabel('Ribbon area [cm^2]')
       a8.scatter(Rbarea[mask & mask_sep1], area_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       a9.scatter(fluxratio[mask_cme & mask], area_hed[mask_cme & mask], color=amap(8), marker='o', s=30,
                  facecolor='none', )
       a9.set_yscale('log')
       a9.scatter(fluxratio[mask & mask_sep1], area_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       a9.set_xlabel('Flux: ratio [%]')
       a10.scatter(arearatio[mask_cme & mask],area_hed[mask_cme & mask], color=amap(8), marker='o', s=30,
                   facecolor='none', )
       a10.set_yscale('log')
       a10.set_xlabel('Area: ratio [%]')
       a10.scatter(arearatio[mask & mask_sep1], area_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       '''coefficients = np.polyfit(np.log10(E_total[mask_pho&mask]), np.log10(area_hed[mask_pho&mask]), 1)
       corr_coefficient_none,p_value_none=pearsonr(np.log10(E_total[mask_pho&mask]),np.log10(area_hed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.log10(E_total[mask_pho].min()), np.log10(E_total[mask_pho].max()), 100)
       y_fit = polynomial(x_fit)
       ax1.plot(10**x_fit, 10**y_fit, color=smap(1), linestyle='solid',alpha=1,linewidth=0.5,label='r={:.2f}-slow'.format(corr_coefficient_none))'''
    elif type ==2:
        a1.scatter(T[mask_cme & mask], area_hed[mask_cme & mask], color=amap(3), marker='^', s=30,
                   label='>800 km/s', facecolor='none')
        a1.scatter(T[mask & mask_sep1], area_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        a2.scatter(EM[mask_cme & mask], area_hed[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')
        a2.scatter(EM[mask & mask_sep1], area_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        a3.scatter(dur[mask_cme & mask] / 60,area_hed[mask_cme & mask], color=amap(3), marker='^', s=30,
                   facecolor='none')
        a3.scatter(dur[mask & mask_sep1] / 60, area_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        a4.scatter(Unsigned[mask_cme & mask],area_hed[mask_cme & mask], color=amap(3), marker='^', s=30,
                   facecolor='none')

        a4.scatter(Unsigned[mask & mask_sep1], area_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        a5.scatter(recflux[mask_cme & mask], area_hed[mask_cme & mask], color=amap(3), marker='^', s=30,
                   facecolor='none')

        a5.scatter(recflux[mask & mask_sep1], area_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        a6.scatter(recrate[mask_cme & mask], area_hed[mask_cme & mask], color=amap(3), marker='^', s=30,
                   facecolor='none')

        a6.scatter(recrate[mask & mask_sep1], area_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        a7.scatter(ARarea[mask_cme & mask], area_hed[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        a7.scatter(ARarea[mask & mask_sep1], area_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        a8.scatter(Rbarea[mask_cme & mask], area_hed[mask_cme & mask], color=amap(3), marker='^', facecolor='none', s=30)

        a8.scatter(Rbarea[mask & mask_sep1],area_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        a9.scatter(fluxratio[mask_cme & mask], area_hed[mask_cme & mask], color=amap(3), marker='^', s=30,
                   facecolor='none')

        a9.scatter(fluxratio[mask & mask_sep1], area_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        a10.scatter(arearatio[mask_cme & mask],area_hed[mask_cme & mask], color=amap(3), marker='^', s=30,
                    facecolor='none')

        a10.scatter(arearatio[mask & mask_sep1], area_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        '''coefficients = np.polyfit(np.log10(E_total[mask_pho&mask]), np.log10(area_hed[mask_pho&mask]), 1)
        corr_coefficient_halo, p_value_halo = pearsonr(np.log10(E_total[mask_pho&mask]), np.log10(area_hed[mask_pho&mask]))
        polynomial = np.poly1d(coefficients)
        y_fit = polynomial(x_fit)
        ax1.plot(10**x_fit, 10 ** y_fit, color=smap(5), linestyle='solid', alpha=1, linewidth=0.5,
                 label='r={:.2f}-fast'.format(corr_coefficient_halo))'''

for type in speedtype.unique():
    mask = speedtype == type
    if type ==1:
       b1.scatter(T[mask_cme&mask],flux_hed[mask_cme&mask],color=amap(8),marker='o',facecolor='none',s=30,label='<800 km/s')
       b1.set_yscale('log')
       b1.set_ylabel('flux_hed[erb cm^-1] ')
       b1.set_xlabel('Peak temperature [MK]')
       b1.scatter(T[mask & mask_sep1],flux_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)

       b2.scatter(EM[mask_cme & mask], flux_hed[mask_cme & mask], color=amap(7), marker='o', facecolor='none',s=30)
       b2.set_yscale('log')
       b2.set_xscale('log')
       b2.set_xlabel('EM [1e48 cm-3]')
       b2.scatter(EM[mask & mask_sep1], flux_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       b3.scatter(dur[mask_cme & mask]/60, flux_hed[mask_cme & mask], color=amap(8), marker='o', facecolor='none',s=30)
       b3.set_yscale('log')
       b3.set_xlabel('bOES duration [min]')
       b3.scatter(dur[mask & mask_sep1]/60, flux_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       b4.scatter(Unsigned[mask_cme & mask], flux_hed[mask_cme & mask], color=amap(8), marker='o', facecolor='none',s=30)
       b4.set_yscale('log')
       b4.set_xscale('log')
       b4.set_xlabel('Unsibned AR flux [Mx]')
       b4.scatter(Unsigned[mask & mask_sep1], flux_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       b5.scatter(recflux[mask_cme & mask], flux_hed[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       b5.set_yscale('log')
       b5.set_xscale('log')
       b5.set_xlabel('Reconnection flux [Mx]')
       b5.scatter(recflux[mask & mask_sep1], flux_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       b6.scatter(recrate[mask_cme & mask], flux_hed[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       b6.set_yscale('log')
       b6.set_xscale('log')
       b6.set_xlabel('Reconnection flux rate [Mx/s]')
       b6.scatter(recrate[mask & mask_sep1], flux_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       b7.scatter(ARarea[mask_cme & mask], flux_hed[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       b7.set_yscale('log')
       b7.set_xscale('log')
       b7.set_xlabel('AR area [cm^2]')
       b7.scatter(ARarea[mask & mask_sep1], flux_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       b8.scatter(Rbarea[mask_cme & mask], flux_hed[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                  s=30)
       b8.set_yscale('log')
       b8.set_xscale('log')
       b8.set_xlabel('Ribbon area [cm^2]')
       b8.scatter(Rbarea[mask & mask_sep1], flux_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       b9.scatter(fluxratio[mask_cme & mask], flux_hed[mask_cme & mask], color=amap(8), marker='o', s=30,facecolor='none',)
       b9.set_yscale('log')
       b9.scatter(fluxratio[mask & mask_sep1], flux_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       b9.set_xlabel('Flux: ratio [%]')
       b10.scatter(arearatio[mask_cme & mask], flux_hed[mask_cme & mask], color=amap(8), marker='o', s=30,
                  facecolor='none', )
       b10.set_yscale('log')
       b10.set_xlabel('Area: ratio [%]')
       b10.scatter(arearatio[mask & mask_sep1], flux_hed[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       '''coefficients = np.polyfit(np.lob10(flux_hed[mask_pho&mask]), np.lob10(area_hed[mask_pho&mask]), 1)
       corr_coefficient_none,p_value_none=pearsonr(np.lob10(flux_hed[mask_pho&mask]),np.lob10(area_hed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.lob10(flux_hed[mask_pho].min()), np.lob10(flux_hed[mask_pho].max()), 100)
       y_fit = polynomial(x_fit)
       ax1.plot(10**x_fit, 10**y_fit, color=smap(1), linestyle='solid',alpha=1,linewidth=0.5,label='r={:.2f}-slow'.format(corr_coefficient_none))'''
    elif type ==2:
        b1.scatter(T[mask_cme&mask],flux_hed[mask_cme & mask], color=amap(3), marker='^',s=30,
                    label='>800 km/s', facecolor='none')
        b1.scatter(T[mask&mask_sep1],flux_hed[mask&mask_sep1],color=cmap(1),marker='^',s=30)
        b2.scatter(EM[mask_cme & mask], flux_hed[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')
        b2.scatter(EM[mask & mask_sep1], flux_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        b3.scatter(dur[mask_cme & mask]/60, flux_hed[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')
        b3.scatter(dur[mask & mask_sep1]/60, flux_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        b4.scatter(Unsigned[mask_cme & mask], flux_hed[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        b4.scatter(Unsigned[mask & mask_sep1],flux_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        b5.scatter(recflux[mask_cme & mask], flux_hed[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        b5.scatter(recflux[mask & mask_sep1], flux_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        b6.scatter(recrate[mask_cme & mask], flux_hed[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        b6.scatter(recrate[mask & mask_sep1], flux_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        b7.scatter(ARarea[mask_cme & mask], flux_hed[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        b7.scatter(ARarea[mask & mask_sep1], flux_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        b8.scatter(Rbarea[mask_cme & mask], flux_hed[mask_cme & mask], color=amap(3), marker='^', facecolor='none',s=30)


        b8.scatter(Rbarea[mask & mask_sep1], flux_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        b9.scatter(fluxratio[mask_cme & mask], flux_hed[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        b9.scatter(fluxratio[mask & mask_sep1], flux_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        b10.scatter(arearatio[mask_cme & mask], flux_hed[mask_cme & mask], color=amap(3), marker='^', s=30,
                   facecolor='none')

        b10.scatter(arearatio[mask & mask_sep1], flux_hed[mask & mask_sep1], color=cmap(1), marker='^', s=30)

for type in speedtype.unique():
    mask = speedtype == type
    if type ==1:
       c1.scatter(T[mask_cme&mask],shear[mask_cme&mask],color=amap(8),marker='o',facecolor='none',s=30,label='<800 km/s')

       c1.set_ylabel('shear[erc cm^-1] ')
       c1.set_xlabel('Peak temperature [MK]')
       c1.scatter(T[mask & mask_sep1],shear[mask & mask_sep1], color=cmap(1), marker='o', s=30)

       c2.scatter(EM[mask_cme & mask], shear[mask_cme & mask], color=amap(7), marker='o', facecolor='none',s=30)

       c2.set_xscale('log')
       c2.set_xlabel('EM [1e48 cm-3]')
       c2.scatter(EM[mask & mask_sep1], shear[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       c3.scatter(dur[mask_cme & mask]/60, shear[mask_cme & mask], color=amap(8), marker='o', facecolor='none',s=30)

       c3.set_xlabel('GOES duration [min]')
       c3.scatter(dur[mask & mask_sep1]/60, shear[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       c4.scatter(Unsigned[mask_cme & mask], shear[mask_cme & mask], color=amap(8), marker='o', facecolor='none',s=30)

       c4.set_xscale('log')
       c4.set_xlabel('Unsicned AR flux [Mx]')
       c4.scatter(Unsigned[mask & mask_sep1], shear[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       c5.scatter(recflux[mask_cme & mask], shear[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)

       c5.set_xscale('log')
       c5.set_xlabel('Reconnection flux [Mx]')
       c5.scatter(recflux[mask & mask_sep1], shear[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       c6.scatter(recrate[mask_cme & mask], shear[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)

       c6.set_xscale('log')
       c6.set_xlabel('Reconnection flux rate [Mx/s]')
       c6.scatter(recrate[mask & mask_sep1], shear[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       c7.scatter(ARarea[mask_cme & mask], shear[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)

       c7.set_xscale('log')
       c7.set_xlabel('AR area [cm^2]')
       c7.scatter(ARarea[mask & mask_sep1], shear[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       c8.scatter(Rbarea[mask_cme & mask], shear[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                  s=30)

       c8.set_xscale('log')
       c8.set_xlabel('Ribbon area [cm^2]')
       c8.scatter(Rbarea[mask & mask_sep1], shear[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       c9.scatter(fluxratio[mask_cme & mask], shear[mask_cme & mask], color=amap(8), marker='o', s=30,facecolor='none',)

       c9.scatter(fluxratio[mask & mask_sep1], shear[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       c9.set_xlabel('Flux: ratio [%]')
       c10.scatter(arearatio[mask_cme & mask], shear[mask_cme & mask], color=amap(8), marker='o', s=30,
                  facecolor='none', )

       c10.set_xlabel('Area: ratio [%]')
       c10.scatter(arearatio[mask & mask_sep1], shear[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       '''coefficients = np.polyfit(np.loc10(shear[mask_pho&mask]), np.loc10(area_hed[mask_pho&mask]), 1)
       corr_coefficient_none,p_value_none=pearsonr(np.loc10(shear[mask_pho&mask]),np.loc10(area_hed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.loc10(shear[mask_pho].min()), np.loc10(shear[mask_pho].max()), 100)
       y_fit = polynomial(x_fit)
       ax1.plot(10**x_fit, 10**y_fit, color=smap(1), linestyle='solid',alpha=1,linewidth=0.5,label='r={:.2f}-slow'.format(corr_coefficient_none))'''
    elif type ==2:
        c1.scatter(T[mask_cme&mask],shear[mask_cme & mask], color=amap(3), marker='^',s=30,
                    label='>800 km/s', facecolor='none')
        c1.scatter(T[mask&mask_sep1],shear[mask&mask_sep1],color=cmap(1),marker='^',s=30)
        c2.scatter(EM[mask_cme & mask], shear[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')
        c2.scatter(EM[mask & mask_sep1], shear[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        c3.scatter(dur[mask_cme & mask]/60, shear[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')
        c3.scatter(dur[mask & mask_sep1]/60, shear[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        c4.scatter(Unsigned[mask_cme & mask], shear[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        c4.scatter(Unsigned[mask & mask_sep1],shear[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        c5.scatter(recflux[mask_cme & mask], shear[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        c5.scatter(recflux[mask & mask_sep1], shear[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        c6.scatter(recrate[mask_cme & mask], shear[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        c6.scatter(recrate[mask & mask_sep1], shear[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        c7.scatter(ARarea[mask_cme & mask], shear[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        c7.scatter(ARarea[mask & mask_sep1], shear[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        c8.scatter(Rbarea[mask_cme & mask], shear[mask_cme & mask], color=amap(3), marker='^', facecolor='none',s=30)


        c8.scatter(Rbarea[mask & mask_sep1], shear[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        c9.scatter(fluxratio[mask_cme & mask], shear[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        c9.scatter(fluxratio[mask & mask_sep1], shear[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        c10.scatter(arearatio[mask_cme & mask], shear[mask_cme & mask], color=amap(3), marker='^', s=30,
                   facecolor='none')

        c10.scatter(arearatio[mask & mask_sep1], shear[mask & mask_sep1], color=cmap(1), marker='^', s=30)


for type in speedtype.unique():
    mask = speedtype == type
    if type ==1:
       d1.scatter(T[mask_cme&mask],uj_mean[mask_cme&mask],color=amap(8),marker='o',facecolor='none',s=30,label='<800 km/s')
       d1.set_yscale('log')
       d1.set_ylabel('uj_mean[erd cm^-1] ')
       d1.set_xlabel('Peak temperature [MK]')
       d1.scatter(T[mask & mask_sep1],uj_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)

       d2.scatter(EM[mask_cme & mask], uj_mean[mask_cme & mask], color=amap(7), marker='o', facecolor='none',s=30)
       d2.set_yscale('log')
       d2.set_xscale('log')
       d2.set_xlabel('EM [1e48 cm-3]')
       d2.scatter(EM[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       d3.scatter(dur[mask_cme & mask]/60, uj_mean[mask_cme & mask], color=amap(8), marker='o', facecolor='none',s=30)
       d3.set_yscale('log')
       d3.set_xlabel('dOES duration [min]')
       d3.scatter(dur[mask & mask_sep1]/60, uj_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       d4.scatter(Unsigned[mask_cme & mask], uj_mean[mask_cme & mask], color=amap(8), marker='o', facecolor='none',s=30)
       d4.set_yscale('log')
       d4.set_xscale('log')
       d4.set_xlabel('Unsidned AR flux [Mx]')
       d4.scatter(Unsigned[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       d5.scatter(recflux[mask_cme & mask], uj_mean[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       d5.set_yscale('log')
       d5.set_xscale('log')
       d5.set_xlabel('Reconnection flux [Mx]')
       d5.scatter(recflux[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       d6.scatter(recrate[mask_cme & mask], uj_mean[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       d6.set_yscale('log')
       d6.set_xscale('log')
       d6.set_xlabel('Reconnection flux rate [Mx/s]')
       d6.scatter(recrate[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       d7.scatter(ARarea[mask_cme & mask], uj_mean[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       d7.set_yscale('log')
       d7.set_xscale('log')
       d7.set_xlabel('AR area [cm^2]')
       d7.scatter(ARarea[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       d8.scatter(Rbarea[mask_cme & mask], uj_mean[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                  s=30)
       d8.set_yscale('log')
       d8.set_xscale('log')
       d8.set_xlabel('Ribbon area [cm^2]')
       d8.scatter(Rbarea[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       d9.scatter(fluxratio[mask_cme & mask], uj_mean[mask_cme & mask], color=amap(8), marker='o', s=30,facecolor='none',)
       d9.set_yscale('log')
       d9.scatter(fluxratio[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       d9.set_xlabel('Flux: ratio [%]')
       d10.scatter(arearatio[mask_cme & mask], uj_mean[mask_cme & mask], color=amap(8), marker='o', s=30,
                  facecolor='none', )
       d10.set_yscale('log')
       d10.set_xlabel('Area: ratio [%]')
       d10.scatter(arearatio[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       '''coefficients = np.polyfit(np.lod10(uj_mean[mask_pho&mask]), np.lod10(area_hed[mask_pho&mask]), 1)
       corr_coefficient_none,p_value_none=pearsonr(np.lod10(uj_mean[mask_pho&mask]),np.lod10(area_hed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.lod10(uj_mean[mask_pho].min()), np.lod10(uj_mean[mask_pho].max()), 100)
       y_fit = polynomial(x_fit)
       ax1.plot(10**x_fit, 10**y_fit, color=smap(1), linestyle='solid',alpha=1,linewidth=0.5,label='r={:.2f}-slow'.format(corr_coefficient_none))'''
    elif type ==2:
        d1.scatter(T[mask_cme&mask],uj_mean[mask_cme & mask], color=amap(3), marker='^',s=30,
                    label='>800 km/s', facecolor='none')
        d1.scatter(T[mask&mask_sep1],uj_mean[mask&mask_sep1],color=cmap(1),marker='^',s=30)
        d2.scatter(EM[mask_cme & mask], uj_mean[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')
        d2.scatter(EM[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        d3.scatter(dur[mask_cme & mask]/60, uj_mean[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')
        d3.scatter(dur[mask & mask_sep1]/60, uj_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        d4.scatter(Unsigned[mask_cme & mask], uj_mean[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        d4.scatter(Unsigned[mask & mask_sep1],uj_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        d5.scatter(recflux[mask_cme & mask], uj_mean[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        d5.scatter(recflux[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        d6.scatter(recrate[mask_cme & mask], uj_mean[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        d6.scatter(recrate[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        d7.scatter(ARarea[mask_cme & mask], uj_mean[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        d7.scatter(ARarea[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        d8.scatter(Rbarea[mask_cme & mask], uj_mean[mask_cme & mask], color=amap(3), marker='^', facecolor='none',s=30)


        d8.scatter(Rbarea[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        d9.scatter(fluxratio[mask_cme & mask], uj_mean[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        d9.scatter(fluxratio[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        d10.scatter(arearatio[mask_cme & mask], uj_mean[mask_cme & mask], color=amap(3), marker='^', s=30,
                   facecolor='none')

        d10.scatter(arearatio[mask & mask_sep1], uj_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)



for type in speedtype.unique():
    mask = speedtype == type
    if type ==1:
       e1.scatter(T[mask_cme&mask],j_t[mask_cme&mask],color=amap(8),marker='o',facecolor='none',s=30,label='<800 km/s')
       e1.set_yscale('log')
       e1.set_ylabel('j_t[ere cm^-1] ')
       e1.set_xlabel('Peak temperature [MK]')
       e1.scatter(T[mask & mask_sep1],j_t[mask & mask_sep1], color=cmap(1), marker='o', s=30)

       e2.scatter(EM[mask_cme & mask], j_t[mask_cme & mask], color=amap(7), marker='o', facecolor='none',s=30)
       e2.set_yscale('log')
       e2.set_xscale('log')
       e2.set_xlabel('EM [1e48 cm-3]')
       e2.scatter(EM[mask & mask_sep1], j_t[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       e3.scatter(dur[mask_cme & mask]/60, j_t[mask_cme & mask], color=amap(8), marker='o', facecolor='none',s=30)
       e3.set_yscale('log')
       e3.set_xlabel('eOES duration [min]')
       e3.scatter(dur[mask & mask_sep1]/60, j_t[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       e4.scatter(Unsigned[mask_cme & mask], j_t[mask_cme & mask], color=amap(8), marker='o', facecolor='none',s=30)
       e4.set_yscale('log')
       e4.set_xscale('log')
       e4.set_xlabel('Unsiened AR flux [Mx]')
       e4.scatter(Unsigned[mask & mask_sep1], j_t[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       e5.scatter(recflux[mask_cme & mask], j_t[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       e5.set_yscale('log')
       e5.set_xscale('log')
       e5.set_xlabel('Reconnection flux [Mx]')
       e5.scatter(recflux[mask & mask_sep1], j_t[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       e6.scatter(recrate[mask_cme & mask], j_t[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       e6.set_yscale('log')
       e6.set_xscale('log')
       e6.set_xlabel('Reconnection flux rate [Mx/s]')
       e6.scatter(recrate[mask & mask_sep1], j_t[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       e7.scatter(ARarea[mask_cme & mask], j_t[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       e7.set_yscale('log')
       e7.set_xscale('log')
       e7.set_xlabel('AR area [cm^2]')
       e7.scatter(ARarea[mask & mask_sep1], j_t[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       e8.scatter(Rbarea[mask_cme & mask], j_t[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                  s=30)
       e8.set_yscale('log')
       e8.set_xscale('log')
       e8.set_xlabel('Ribbon area [cm^2]')
       e8.scatter(Rbarea[mask & mask_sep1], j_t[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       e9.scatter(fluxratio[mask_cme & mask], j_t[mask_cme & mask], color=amap(8), marker='o', s=30,facecolor='none',)
       e9.set_yscale('log')
       e9.scatter(fluxratio[mask & mask_sep1], j_t[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       e9.set_xlabel('Flux: ratio [%]')
       e10.scatter(arearatio[mask_cme & mask], j_t[mask_cme & mask], color=amap(8), marker='o', s=30,
                  facecolor='none', )
       e10.set_yscale('log')
       e10.set_xlabel('Area: ratio [%]')
       e10.scatter(arearatio[mask & mask_sep1], j_t[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       '''coefficients = np.polyfit(np.loe10(j_t[mask_pho&mask]), np.loe10(area_hed[mask_pho&mask]), 1)
       corr_coefficient_none,p_value_none=pearsonr(np.loe10(j_t[mask_pho&mask]),np.loe10(area_hed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.loe10(j_t[mask_pho].min()), np.loe10(j_t[mask_pho].max()), 100)
       y_fit = polynomial(x_fit)
       ax1.plot(10**x_fit, 10**y_fit, color=smap(1), linestyle='solid',alpha=1,linewidth=0.5,label='r={:.2f}-slow'.format(corr_coefficient_none))'''
    elif type ==2:
        e1.scatter(T[mask_cme&mask],j_t[mask_cme & mask], color=amap(3), marker='^',s=30,
                    label='>800 km/s', facecolor='none')
        e1.scatter(T[mask&mask_sep1],j_t[mask&mask_sep1],color=cmap(1),marker='^',s=30)
        e2.scatter(EM[mask_cme & mask], j_t[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')
        e2.scatter(EM[mask & mask_sep1], j_t[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        e3.scatter(dur[mask_cme & mask]/60, j_t[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')
        e3.scatter(dur[mask & mask_sep1]/60, j_t[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        e4.scatter(Unsigned[mask_cme & mask], j_t[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        e4.scatter(Unsigned[mask & mask_sep1],j_t[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        e5.scatter(recflux[mask_cme & mask], j_t[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        e5.scatter(recflux[mask & mask_sep1], j_t[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        e6.scatter(recrate[mask_cme & mask], j_t[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        e6.scatter(recrate[mask & mask_sep1], j_t[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        e7.scatter(ARarea[mask_cme & mask], j_t[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        e7.scatter(ARarea[mask & mask_sep1], j_t[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        e8.scatter(Rbarea[mask_cme & mask], j_t[mask_cme & mask], color=amap(3), marker='^', facecolor='none',s=30)


        e8.scatter(Rbarea[mask & mask_sep1], j_t[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        e9.scatter(fluxratio[mask_cme & mask], j_t[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        e9.scatter(fluxratio[mask & mask_sep1], j_t[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        e10.scatter(arearatio[mask_cme & mask], j_t[mask_cme & mask], color=amap(3), marker='^', s=30,
                   facecolor='none')

        e10.scatter(arearatio[mask & mask_sep1], j_t[mask & mask_sep1], color=cmap(1), marker='^', s=30)


for type in speedtype.unique():
    mask = speedtype == type
    if type ==1:
       f1.scatter(T[mask_cme&mask],uhc_mean[mask_cme&mask],color=amap(8),marker='o',facecolor='none',s=30,label='<800 km/s')
       f1.set_yscale('log')
       f1.set_ylabel('uhc_mean[erf cm^-1] ')
       f1.set_xlabel('Peak temperature [MK]')
       f1.scatter(T[mask & mask_sep1],uhc_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)

       f2.scatter(EM[mask_cme & mask], uhc_mean[mask_cme & mask], color=amap(7), marker='o', facecolor='none',s=30)
       f2.set_yscale('log')
       f2.set_xscale('log')
       f2.set_xlabel('EM [1e48 cm-3]')
       f2.scatter(EM[mask & mask_sep1], uhc_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       f3.scatter(dur[mask_cme & mask]/60, uhc_mean[mask_cme & mask], color=amap(8), marker='o', facecolor='none',s=30)
       f3.set_yscale('log')
       f3.set_xlabel('fOES duration [min]')
       f3.scatter(dur[mask & mask_sep1]/60, uhc_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       f4.scatter(Unsigned[mask_cme & mask], uhc_mean[mask_cme & mask], color=amap(8), marker='o', facecolor='none',s=30)
       f4.set_yscale('log')
       f4.set_xscale('log')
       f4.set_xlabel('Unsigned AR flux [Mx]')
       f4.scatter(Unsigned[mask & mask_sep1], uhc_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       f5.scatter(recflux[mask_cme & mask], uhc_mean[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       f5.set_yscale('log')
       f5.set_xscale('log')
       f5.set_xlabel('Reconnection flux [Mx]')
       f5.scatter(recflux[mask & mask_sep1], uhc_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       f6.scatter(recrate[mask_cme & mask], uhc_mean[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       f6.set_yscale('log')
       f6.set_xscale('log')
       f6.set_xlabel('Reconnection flux rate [Mx/s]')
       f6.scatter(recrate[mask & mask_sep1], uhc_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       f7.scatter(ARarea[mask_cme & mask], uhc_mean[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       f7.set_yscale('log')
       f7.set_xscale('log')
       f7.set_xlabel('AR area [cm^2]')
       f7.scatter(ARarea[mask & mask_sep1], uhc_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       f8.scatter(Rbarea[mask_cme & mask], uhc_mean[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                  s=30)
       f8.set_yscale('log')
       f8.set_xscale('log')
       f8.set_xlabel('Ribbon area [cm^2]')
       f8.scatter(Rbarea[mask & mask_sep1], uhc_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       f9.scatter(fluxratio[mask_cme & mask], uhc_mean[mask_cme & mask], color=amap(8), marker='o', s=30,facecolor='none',)
       f9.set_yscale('log')
       f9.scatter(fluxratio[mask & mask_sep1], uhc_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       f9.set_xlabel('Flux: ratio [%]')
       f10.scatter(arearatio[mask_cme & mask], uhc_mean[mask_cme & mask], color=amap(8), marker='o', s=30,
                  facecolor='none', )
       f10.set_yscale('log')
       f10.set_xlabel('Area: ratio [%]')
       f10.scatter(arearatio[mask & mask_sep1], uhc_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       '''coefficients = np.polyfit(np.lof10(uhc_mean[mask_pho&mask]), np.lof10(area_hed[mask_pho&mask]), 1)
       corr_coefficient_none,p_value_none=pearsonr(np.lof10(uhc_mean[mask_pho&mask]),np.lof10(area_hed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.lof10(uhc_mean[mask_pho].min()), np.lof10(uhc_mean[mask_pho].max()), 100)
       y_fit = polynomial(x_fit)
       ax1.plot(10**x_fit, 10**y_fit, color=smap(1), linestyle='solid',alpha=1,linewidth=0.5,label='r={:.2f}-slow'.format(corr_coefficient_none))'''
    elif type ==2:
        f1.scatter(T[mask_cme&mask],uhc_mean[mask_cme & mask], color=amap(3), marker='^',s=30,
                    label='>800 km/s', facecolor='none')
        f1.scatter(T[mask&mask_sep1],uhc_mean[mask&mask_sep1],color=cmap(1),marker='^',s=30)
        f2.scatter(EM[mask_cme & mask], uhc_mean[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')
        f2.scatter(EM[mask & mask_sep1], uhc_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        f3.scatter(dur[mask_cme & mask]/60, uhc_mean[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')
        f3.scatter(dur[mask & mask_sep1]/60, uhc_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        f4.scatter(Unsigned[mask_cme & mask], uhc_mean[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        f4.scatter(Unsigned[mask & mask_sep1],uhc_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        f5.scatter(recflux[mask_cme & mask], uhc_mean[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        f5.scatter(recflux[mask & mask_sep1], uhc_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        f6.scatter(recrate[mask_cme & mask], uhc_mean[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        f6.scatter(recrate[mask & mask_sep1], uhc_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        f7.scatter(ARarea[mask_cme & mask], uhc_mean[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        f7.scatter(ARarea[mask & mask_sep1], uhc_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        f8.scatter(Rbarea[mask_cme & mask], uhc_mean[mask_cme & mask], color=amap(3), marker='^', facecolor='none',s=30)


        f8.scatter(Rbarea[mask & mask_sep1], uhc_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        f9.scatter(fluxratio[mask_cme & mask], uhc_mean[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        f9.scatter(fluxratio[mask & mask_sep1], uhc_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        f10.scatter(arearatio[mask_cme & mask], uhc_mean[mask_cme & mask], color=amap(3), marker='^', s=30,
                   facecolor='none')

        f10.scatter(arearatio[mask & mask_sep1], uhc_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)


for type in speedtype.unique():
    mask = speedtype == type
    if type ==1:
       h1.scatter(T[mask_cme&mask],hc_total[mask_cme&mask],color=amap(8),marker='o',facecolor='none',s=30,label='<800 km/s')
       h1.set_yscale('log')
       h1.set_ylabel('hc_total[erh cm^-1] ')
       h1.set_xlabel('Peak temperature [MK]')
       h1.scatter(T[mask & mask_sep1],hc_total[mask & mask_sep1], color=cmap(1), marker='o', s=30)

       h2.scatter(EM[mask_cme & mask], hc_total[mask_cme & mask], color=amap(7), marker='o', facecolor='none',s=30)
       h2.set_yscale('log')
       h2.set_xscale('log')
       h2.set_xlabel('EM [1e48 cm-3]')
       h2.scatter(EM[mask & mask_sep1], hc_total[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       h3.scatter(dur[mask_cme & mask]/60, hc_total[mask_cme & mask], color=amap(8), marker='o', facecolor='none',s=30)
       h3.set_yscale('log')
       h3.set_xlabel('GOES duration [min]')
       h3.scatter(dur[mask & mask_sep1]/60, hc_total[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       h4.scatter(Unsigned[mask_cme & mask], hc_total[mask_cme & mask], color=amap(8), marker='o', facecolor='none',s=30)
       h4.set_yscale('log')
       h4.set_xscale('log')
       h4.set_xlabel('Unsigned AR flux [Mx]')
       h4.scatter(Unsigned[mask & mask_sep1], hc_total[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       h5.scatter(recflux[mask_cme & mask], hc_total[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       h5.set_yscale('log')
       h5.set_xscale('log')
       h5.set_xlabel('Reconnection flux [Mx]')
       h5.scatter(recflux[mask & mask_sep1], hc_total[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       h6.scatter(recrate[mask_cme & mask], hc_total[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       h6.set_yscale('log')
       h6.set_xscale('log')
       h6.set_xlabel('Reconnection flux rate [Mx/s]')
       h6.scatter(recrate[mask & mask_sep1], hc_total[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       h7.scatter(ARarea[mask_cme & mask], hc_total[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       h7.set_yscale('log')
       h7.set_xscale('log')
       h7.set_xlabel('AR area [cm^2]')
       h7.scatter(ARarea[mask & mask_sep1], hc_total[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       h8.scatter(Rbarea[mask_cme & mask], hc_total[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                  s=30)
       h8.set_yscale('log')
       h8.set_xscale('log')
       h8.set_xlabel('Ribbon area [cm^2]')
       h8.scatter(Rbarea[mask & mask_sep1], hc_total[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       h9.scatter(fluxratio[mask_cme & mask], hc_total[mask_cme & mask], color=amap(8), marker='o', s=30,facecolor='none',)
       h9.set_yscale('log')
       h9.scatter(fluxratio[mask & mask_sep1], hc_total[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       h9.set_xlabel('Flux: ratio [%]')
       h10.scatter(arearatio[mask_cme & mask], hc_total[mask_cme & mask], color=amap(8), marker='o', s=30,
                  facecolor='none', )
       h10.set_yscale('log')
       h10.set_xlabel('Area: ratio [%]')
       h10.scatter(arearatio[mask & mask_sep1], hc_total[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       '''coefficients = np.polyfit(np.loh10(hc_total[mask_pho&mask]), np.loh10(area_hed[mask_pho&mask]), 1)
       corr_coefficient_none,p_value_none=pearsonr(np.loh10(hc_total[mask_pho&mask]),np.loh10(area_hed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.loh10(hc_total[mask_pho].min()), np.loh10(hc_total[mask_pho].max()), 100)
       y_fit = polynomial(x_fit)
       ax1.plot(10**x_fit, 10**y_fit, color=smap(1), linestyle='solid',alpha=1,linewidth=0.5,label='r={:.2f}-slow'.format(corr_coefficient_none))'''
    elif type ==2:
        h1.scatter(T[mask_cme&mask],hc_total[mask_cme & mask], color=amap(3), marker='^',s=30,
                    label='>800 km/s', facecolor='none')
        h1.scatter(T[mask&mask_sep1],hc_total[mask&mask_sep1],color=cmap(1),marker='^',s=30)
        h2.scatter(EM[mask_cme & mask], hc_total[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')
        h2.scatter(EM[mask & mask_sep1], hc_total[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        h3.scatter(dur[mask_cme & mask]/60, hc_total[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')
        h3.scatter(dur[mask & mask_sep1]/60, hc_total[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        h4.scatter(Unsigned[mask_cme & mask], hc_total[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        h4.scatter(Unsigned[mask & mask_sep1],hc_total[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        h5.scatter(recflux[mask_cme & mask], hc_total[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        h5.scatter(recflux[mask & mask_sep1], hc_total[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        h6.scatter(recrate[mask_cme & mask], hc_total[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        h6.scatter(recrate[mask & mask_sep1], hc_total[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        h7.scatter(ARarea[mask_cme & mask], hc_total[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        h7.scatter(ARarea[mask & mask_sep1], hc_total[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        h8.scatter(Rbarea[mask_cme & mask], hc_total[mask_cme & mask], color=amap(3), marker='^', facecolor='none',s=30)


        h8.scatter(Rbarea[mask & mask_sep1], hc_total[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        h9.scatter(fluxratio[mask_cme & mask], hc_total[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        h9.scatter(fluxratio[mask & mask_sep1], hc_total[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        h10.scatter(arearatio[mask_cme & mask], hc_total[mask_cme & mask], color=amap(3), marker='^', s=30,
                   facecolor='none')

        h10.scatter(arearatio[mask & mask_sep1], hc_total[mask & mask_sep1], color=cmap(1), marker='^', s=30)


for type in speedtype.unique():
    mask = speedtype == type
    if type ==1:
       i1.scatter(T[mask_cme&mask],gbh_mean[mask_cme&mask],color=amap(8),marker='o',facecolor='none',s=30,label='<800 km/s')
       i1.set_yscale('log')
       i1.set_ylabel('gbh_mean[eri cm^-1] ')
       i1.set_xlabel('Peak temperature [MK]')
       i1.scatter(T[mask & mask_sep1],gbh_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)

       i2.scatter(EM[mask_cme & mask], gbh_mean[mask_cme & mask], color=amap(7), marker='o', facecolor='none',s=30)
       i2.set_yscale('log')
       i2.set_xscale('log')
       i2.set_xlabel('EM [1e48 cm-3]')
       i2.scatter(EM[mask & mask_sep1], gbh_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       i3.scatter(dur[mask_cme & mask]/60, gbh_mean[mask_cme & mask], color=amap(8), marker='o', facecolor='none',s=30)
       i3.set_yscale('log')
       i3.set_xlabel('iOES duration [min]')
       i3.scatter(dur[mask & mask_sep1]/60, gbh_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       i4.scatter(Unsigned[mask_cme & mask], gbh_mean[mask_cme & mask], color=amap(8), marker='o', facecolor='none',s=30)
       i4.set_yscale('log')
       i4.set_xscale('log')
       i4.set_xlabel('Unsigned AR flux [Mx]')
       i4.scatter(Unsigned[mask & mask_sep1], gbh_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       i5.scatter(recflux[mask_cme & mask], gbh_mean[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       i5.set_yscale('log')
       i5.set_xscale('log')
       i5.set_xlabel('Reconnection flux [Mx]')
       i5.scatter(recflux[mask & mask_sep1], gbh_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       i6.scatter(recrate[mask_cme & mask], gbh_mean[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       i6.set_yscale('log')
       i6.set_xscale('log')
       i6.set_xlabel('Reconnection flux rate [Mx/s]')
       i6.scatter(recrate[mask & mask_sep1], gbh_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       i7.scatter(ARarea[mask_cme & mask], gbh_mean[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)
       i7.set_yscale('log')
       i7.set_xscale('log')
       i7.set_xlabel('AR area [cm^2]')
       i7.scatter(ARarea[mask & mask_sep1], gbh_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       i8.scatter(Rbarea[mask_cme & mask], gbh_mean[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                  s=30)
       i8.set_yscale('log')
       i8.set_xscale('log')
       i8.set_xlabel('Ribbon area [cm^2]')
       i8.scatter(Rbarea[mask & mask_sep1], gbh_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       i9.scatter(fluxratio[mask_cme & mask], gbh_mean[mask_cme & mask], color=amap(8), marker='o', s=30,facecolor='none',)
       i9.set_yscale('log')
       i9.scatter(fluxratio[mask & mask_sep1], gbh_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       i9.set_xlabel('Flux: ratio [%]')
       i10.scatter(arearatio[mask_cme & mask], gbh_mean[mask_cme & mask], color=amap(8), marker='o', s=30,
                  facecolor='none', )
       i10.set_yscale('log')
       i10.set_xlabel('Area: ratio [%]')
       i10.scatter(arearatio[mask & mask_sep1], gbh_mean[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       '''coefficients = np.polyfit(np.loi10(gbh_mean[mask_pho&mask]), np.loi10(area_hed[mask_pho&mask]), 1)
       corr_coefficient_none,p_value_none=pearsonr(np.loi10(gbh_mean[mask_pho&mask]),np.loi10(area_hed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.loi10(gbh_mean[mask_pho].min()), np.loi10(gbh_mean[mask_pho].max()), 100)
       y_fit = polynomial(x_fit)
       ax1.plot(10**x_fit, 10**y_fit, color=smap(1), linestyle='solid',alpha=1,linewidth=0.5,label='r={:.2f}-slow'.format(corr_coefficient_none))'''
    elif type ==2:
        i1.scatter(T[mask_cme&mask],gbh_mean[mask_cme & mask], color=amap(3), marker='^',s=30,
                    label='>800 km/s', facecolor='none')
        i1.scatter(T[mask&mask_sep1],gbh_mean[mask&mask_sep1],color=cmap(1),marker='^',s=30)
        i2.scatter(EM[mask_cme & mask], gbh_mean[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')
        i2.scatter(EM[mask & mask_sep1], gbh_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        i3.scatter(dur[mask_cme & mask]/60, gbh_mean[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')
        i3.scatter(dur[mask & mask_sep1]/60, gbh_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        i4.scatter(Unsigned[mask_cme & mask], gbh_mean[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        i4.scatter(Unsigned[mask & mask_sep1],gbh_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        i5.scatter(recflux[mask_cme & mask], gbh_mean[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        i5.scatter(recflux[mask & mask_sep1], gbh_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        i6.scatter(recrate[mask_cme & mask], gbh_mean[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        i6.scatter(recrate[mask & mask_sep1], gbh_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        i7.scatter(ARarea[mask_cme & mask], gbh_mean[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        i7.scatter(ARarea[mask & mask_sep1], gbh_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        i8.scatter(Rbarea[mask_cme & mask], gbh_mean[mask_cme & mask], color=amap(3), marker='^', facecolor='none',s=30)


        i8.scatter(Rbarea[mask & mask_sep1], gbh_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        i9.scatter(fluxratio[mask_cme & mask], gbh_mean[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        i9.scatter(fluxratio[mask & mask_sep1], gbh_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        i10.scatter(arearatio[mask_cme & mask], gbh_mean[mask_cme & mask], color=amap(3), marker='^', s=30,
                   facecolor='none')

        i10.scatter(arearatio[mask & mask_sep1], gbh_mean[mask & mask_sep1], color=cmap(1), marker='^', s=30)



for type in speedtype.unique():
    mask = speedtype == type
    if type ==1:
       k1.scatter(T[mask_cme&mask],abs(alp[mask_cme&mask]),color=amap(8),marker='o',facecolor='none',s=30,label='<800 km/s')
       k1.set_yscale('log')
       k1.set_ylabel('alp[erk cm^-1] ')
       k1.set_xlabel('Peak temperature [MK]')
       k1.scatter(T[mask & mask_sep1],abs(alp[mask & mask_sep1]), color=cmap(1), marker='o', s=30)

       k2.scatter(EM[mask_cme & mask],abs(alp[mask_cme & mask]), color=amap(7), marker='o', facecolor='none',s=30)
       k2.set_yscale('log')
       k2.set_xscale('log')
       k2.set_xlabel('EM [1e48 cm-3]')
       k2.scatter(EM[mask & mask_sep1], abs(alp[mask & mask_sep1]), color=cmap(1), marker='o', s=30)
       k3.scatter(dur[mask_cme & mask]/60, abs(alp[mask_cme & mask]), color=amap(8), marker='o', facecolor='none',s=30)
       k3.set_yscale('log')
       k3.set_xlabel('kOES duration [min]')
       k3.scatter(dur[mask & mask_sep1]/60, abs(alp[mask & mask_sep1]), color=cmap(1), marker='o', s=30)
       k4.scatter(Unsigned[mask_cme & mask], abs(alp[mask_cme & mask]), color=amap(8), marker='o', facecolor='none',s=30)
       k4.set_yscale('log')
       k4.set_xscale('log')
       k4.set_xlabel('Unsikned AR flux [Mx]')
       k4.scatter(Unsigned[mask & mask_sep1], abs(alp[mask & mask_sep1]), color=cmap(1), marker='o', s=30)
       k5.scatter(recflux[mask_cme & mask], abs(alp[mask_cme & mask]), color=amap(8), marker='o', facecolor='none',
                   s=30)
       k5.set_yscale('log')
       k5.set_xscale('log')
       k5.set_xlabel('Reconnection flux [Mx]')
       k5.scatter(recflux[mask & mask_sep1], abs(alp[mask & mask_sep1]), color=cmap(1), marker='o', s=30)
       k6.scatter(recrate[mask_cme & mask], abs(alp[mask_cme & mask]), color=amap(8), marker='o', facecolor='none',
                   s=30)
       k6.set_yscale('log')
       k6.set_xscale('log')
       k6.set_xlabel('Reconnection flux rate [Mx/s]')
       k6.scatter(recrate[mask & mask_sep1], abs(alp[mask & mask_sep1]), color=cmap(1), marker='o', s=30)
       k7.scatter(ARarea[mask_cme & mask], abs(alp[mask_cme & mask]), color=amap(8), marker='o', facecolor='none',
                   s=30)
       k7.set_yscale('log')
       k7.set_xscale('log')
       k7.set_xlabel('AR area [cm^2]')
       k7.scatter(ARarea[mask & mask_sep1], abs(alp[mask & mask_sep1]), color=cmap(1), marker='o', s=30)
       k8.scatter(Rbarea[mask_cme & mask], abs(alp[mask_cme & mask]), color=amap(8), marker='o', facecolor='none',
                  s=30)
       k8.set_yscale('log')
       k8.set_xscale('log')
       k8.set_xlabel('Ribbon area [cm^2]')
       k8.scatter(Rbarea[mask & mask_sep1], abs(alp[mask & mask_sep1]), color=cmap(1), marker='o', s=30)
       k9.scatter(fluxratio[mask_cme & mask], abs(alp[mask_cme & mask]), color=amap(8), marker='o', s=30,facecolor='none',)
       k9.set_yscale('log')
       k9.scatter(fluxratio[mask & mask_sep1], abs(alp[mask & mask_sep1]), color=cmap(1), marker='o', s=30)
       k9.set_xlabel('Flux: ratio [%]')
       k10.scatter(arearatio[mask_cme & mask], abs(alp[mask_cme & mask]), color=amap(8), marker='o', s=30,
                  facecolor='none', )
       k10.set_yscale('log')
       k10.set_xlabel('Area: ratio [%]')
       k10.scatter(arearatio[mask & mask_sep1], abs(alp[mask & mask_sep1]), color=cmap(1), marker='o', s=30)
       '''coefficients = np.polyfit(np.lok10(alp[mask_pho&mask]), np.lok10(area_hed[mask_pho&mask]), 1)
       corr_coefficient_none,p_value_none=pearsonr(np.lok10(alp[mask_pho&mask]),np.lok10(area_hed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.lok10(alp[mask_pho].min()), np.lok10(alp[mask_pho].max()), 100)
       y_fit = polynomial(x_fit)
       ax1.plot(10**x_fit, 10**y_fit, color=smap(1), linestyle='solid',alpha=1,linewidth=0.5,label='r={:.2f}-slow'.format(corr_coefficient_none))'''
    elif type ==2:
        k1.scatter(T[mask_cme&mask],abs(alp[mask_cme & mask]), color=amap(3), marker='^',s=30,
                    label='>800 km/s', facecolor='none')
        k1.scatter(T[mask&mask_sep1],abs(alp[mask&mask_sep1]),color=cmap(1),marker='^',s=30)
        k2.scatter(EM[mask_cme & mask], abs(alp[mask_cme & mask]), color=amap(3), marker='^', s=30, facecolor='none')
        k2.scatter(EM[mask & mask_sep1], abs(alp[mask & mask_sep1]), color=cmap(1), marker='^', s=30)
        k3.scatter(dur[mask_cme & mask]/60, abs(alp[mask_cme & mask]), color=amap(3), marker='^', s=30, facecolor='none')
        k3.scatter(dur[mask & mask_sep1]/60, abs(alp[mask & mask_sep1]), color=cmap(1), marker='^', s=30)
        k4.scatter(Unsigned[mask_cme & mask], abs(alp[mask_cme & mask]), color=amap(3), marker='^', s=30, facecolor='none')

        k4.scatter(Unsigned[mask & mask_sep1],abs(alp[mask & mask_sep1]), color=cmap(1), marker='^', s=30)
        k5.scatter(recflux[mask_cme & mask], abs(alp[mask_cme & mask]), color=amap(3), marker='^', s=30, facecolor='none')

        k5.scatter(recflux[mask & mask_sep1], abs(alp[mask & mask_sep1]), color=cmap(1), marker='^', s=30)
        k6.scatter(recrate[mask_cme & mask], abs(alp[mask_cme & mask]), color=amap(3), marker='^', s=30, facecolor='none')

        k6.scatter(recrate[mask & mask_sep1], abs(alp[mask & mask_sep1]), color=cmap(1), marker='^', s=30)
        k7.scatter(ARarea[mask_cme & mask],abs(alp[mask_cme & mask]), color=amap(3), marker='^', s=30, facecolor='none')

        k7.scatter(ARarea[mask & mask_sep1], abs(alp[mask & mask_sep1]), color=cmap(1), marker='^', s=30)
        k8.scatter(Rbarea[mask_cme & mask], abs(alp[mask_cme & mask]), color=amap(3), marker='^', facecolor='none',s=30)


        k8.scatter(Rbarea[mask & mask_sep1], abs(alp[mask & mask_sep1]), color=cmap(1), marker='^', s=30)
        k9.scatter(fluxratio[mask_cme & mask], abs(alp[mask_cme & mask]), color=amap(3), marker='^', s=30, facecolor='none')

        k9.scatter(fluxratio[mask & mask_sep1], abs(alp[mask & mask_sep1]), color=cmap(1), marker='^', s=30)
        k10.scatter(arearatio[mask_cme & mask], abs(alp[mask_cme & mask]), color=amap(3), marker='^', s=30,
                   facecolor='none')

        k10.scatter(arearatio[mask & mask_sep1], abs(alp[mask & mask_sep1]), color=cmap(1), marker='^', s=30)


for type in speedtype.unique():
    mask = speedtype == type
    if type ==1:
       l1.scatter(T[mask_cme&mask],nl[mask_cme&mask],color=amap(8),marker='o',facecolor='none',s=30,label='<800 km/s')

       l1.set_ylabel('nl[erl cm^-1] ')
       l1.set_xlabel('Peak temperature [MK]')
       l1.scatter(T[mask & mask_sep1],nl[mask & mask_sep1], color=cmap(1), marker='o', s=30)

       l2.scatter(EM[mask_cme & mask], nl[mask_cme & mask], color=amap(7), marker='o', facecolor='none',s=30)

       l2.set_xscale('log')
       l2.set_xlabel('EM [1e48 cm-3]')
       l2.scatter(EM[mask & mask_sep1], nl[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       l3.scatter(dur[mask_cme & mask]/60, nl[mask_cme & mask], color=amap(8), marker='o', facecolor='none',s=30)

       l3.set_xlabel('GOES duration [min]')
       l3.scatter(dur[mask & mask_sep1]/60, nl[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       l4.scatter(Unsigned[mask_cme & mask], nl[mask_cme & mask], color=amap(8), marker='o', facecolor='none',s=30)

       l4.set_xscale('log')
       l4.set_xlabel('Unsilned AR flux [Mx]')
       l4.scatter(Unsigned[mask & mask_sep1], nl[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       l5.scatter(recflux[mask_cme & mask], nl[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)

       l5.set_xscale('log')
       l5.set_xlabel('Reconnection flux [Mx]')
       l5.scatter(recflux[mask & mask_sep1], nl[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       l6.scatter(recrate[mask_cme & mask], nl[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)

       l6.set_xscale('log')
       l6.set_xlabel('Reconnection flux rate [Mx/s]')
       l6.scatter(recrate[mask & mask_sep1], nl[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       l7.scatter(ARarea[mask_cme & mask], nl[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                   s=30)

       l7.set_xscale('log')
       l7.set_xlabel('AR area [cm^2]')
       l7.scatter(ARarea[mask & mask_sep1], nl[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       l8.scatter(Rbarea[mask_cme & mask], nl[mask_cme & mask], color=amap(8), marker='o', facecolor='none',
                  s=30)

       l8.set_xscale('log')
       l8.set_xlabel('Ribbon area [cm^2]')
       l8.scatter(Rbarea[mask & mask_sep1], nl[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       l9.scatter(fluxratio[mask_cme & mask], nl[mask_cme & mask], color=amap(8), marker='o', s=30,facecolor='none',)

       l9.scatter(fluxratio[mask & mask_sep1], nl[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       l9.set_xlabel('Flux: ratio [%]')
       l10.scatter(arearatio[mask_cme & mask], nl[mask_cme & mask], color=amap(8), marker='o', s=30,
                  facecolor='none', )

       l10.set_xlabel('Area: ratio [%]')
       l10.scatter(arearatio[mask & mask_sep1], nl[mask & mask_sep1], color=cmap(1), marker='o', s=30)
       '''coefficients = np.polyfit(np.lol10(nl[mask_pho&mask]), np.lol10(area_hed[mask_pho&mask]), 1)
       corr_coefficient_none,p_value_none=pearsonr(np.lol10(nl[mask_pho&mask]),np.lol10(area_hed[mask_pho&mask]))
       polynomial = np.poly1d(coefficients)
       x_fit = np.linspace(np.lol10(nl[mask_pho].min()), np.lol10(nl[mask_pho].max()), 100)
       y_fit = polynomial(x_fit)
       ax1.plot(10**x_fit, 10**y_fit, color=smap(1), linestyle='solid',alpha=1,linewidth=0.5,label='r={:.2f}-slow'.format(corr_coefficient_none))'''
    elif type ==2:
        l1.scatter(T[mask_cme&mask],nl[mask_cme & mask], color=amap(3), marker='^',s=30,
                    label='>800 km/s', facecolor='none')
        l1.scatter(T[mask&mask_sep1],nl[mask&mask_sep1],color=cmap(1),marker='^',s=30)
        l2.scatter(EM[mask_cme & mask], nl[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')
        l2.scatter(EM[mask & mask_sep1], nl[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        l3.scatter(dur[mask_cme & mask]/60, nl[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')
        l3.scatter(dur[mask & mask_sep1]/60, nl[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        l4.scatter(Unsigned[mask_cme & mask], nl[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        l4.scatter(Unsigned[mask & mask_sep1],nl[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        l5.scatter(recflux[mask_cme & mask], nl[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        l5.scatter(recflux[mask & mask_sep1], nl[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        l6.scatter(recrate[mask_cme & mask], nl[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        l6.scatter(recrate[mask & mask_sep1], nl[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        l7.scatter(ARarea[mask_cme & mask], nl[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        l7.scatter(ARarea[mask & mask_sep1], nl[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        l8.scatter(Rbarea[mask_cme & mask], nl[mask_cme & mask], color=amap(3), marker='^', facecolor='none',s=30)


        l8.scatter(Rbarea[mask & mask_sep1], nl[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        l9.scatter(fluxratio[mask_cme & mask], nl[mask_cme & mask], color=amap(3), marker='^', s=30, facecolor='none')

        l9.scatter(fluxratio[mask & mask_sep1], nl[mask & mask_sep1], color=cmap(1), marker='^', s=30)
        l10.scatter(arearatio[mask_cme & mask], nl[mask_cme & mask], color=amap(3), marker='^', s=30,
                   facecolor='none')

        l10.scatter(arearatio[mask & mask_sep1], nl[mask & mask_sep1], color=cmap(1), marker='^', s=30)
plt.show()