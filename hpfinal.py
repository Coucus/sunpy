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
        for i  in AR.unique():
          if i==1:
            maskAR= AR != 0
            ax1.scatter(Unsigned[mask_2016 & mask&mask_cme&mask_sep&mask&maskAR], cmespeed[mask_cme & mask&mask_2016&mask_sep&maskAR], color=cmap(5), marker='o',s=60,facecolor='none',alpha=0.7)
            ax1.scatter(Unsigned[mask&mask_sep1&mask_2016&maskAR],cmespeed[mask&mask_sep1&mask_2016&maskAR],color=cmap(1),marker='o',s=80,alpha=1,facecolor='none')
            ax2.scatter(ARarea[mask_2016 & mask & mask_cme & mask_sep&maskAR],
                        cmespeed[mask_2016 & mask & mask_cme & mask_sep&maskAR], color=cmap(5), marker='o', s=60,
                        facecolor='none',
                        alpha=0.7)
            print(len(EM[mask_2016 & mask&mask_cme&mask_sep&mask&maskAR]),len(EM[mask&mask_sep1&mask_2016&maskAR]))
            ax2.scatter(ARarea[mask & mask_sep1 & mask_2016&maskAR], cmespeed[mask & mask_sep1 & mask_2016&maskAR], color=cmap(1),facecolor='none',
                        marker='o', s=80, alpha=1)
            ax3.scatter(recflux[mask_2016 & mask & mask_cme & mask_sep&maskAR],
                        cmespeed[mask_cme & mask & mask_2016 & mask_sep&maskAR],
                        color=cmap(5), marker='o', s=60, facecolor='none', alpha=0.7)
            ax3.scatter(recflux[mask & mask_sep1 & mask_2016&maskAR], cmespeed[mask & mask_sep1 & mask_2016&maskAR], color=cmap(1),
                        marker='o',
                        s=80, facecolor='none', alpha=1)
            ax4.scatter(Rbarea[mask_2016 & mask & mask_cme & mask_sep&maskAR],
                        cmespeed[mask_cme & mask & mask_2016 & mask_sep&maskAR],
                        color=cmap(5), marker='o', s=60, facecolor='none', alpha=0.7)
            ax4.scatter(Rbarea[mask & mask_sep1 & mask_2016&maskAR], cmespeed[mask & mask_sep1 & mask_2016&maskAR], color=cmap(1),
                        marker='o',facecolor='none',
                        s=80, alpha=1)
            ax5.scatter(fluxratio[mask_2016 & mask & mask_cme & mask_sep&maskAR],
                        cmespeed[mask_cme & mask & mask_2016 & mask_sep&maskAR],
                        color=cmap(5), marker='o', s=60, facecolor='none', alpha=0.7)

            ax5.scatter(fluxratio[mask & mask_sep1 & mask_2016&maskAR], cmespeed[mask & mask_sep1 & mask_2016&maskAR], color=cmap(1),
                        marker='o',facecolor='none',
                        s=80, alpha=1)
            ax6.scatter(arearatio[mask_2016 & mask & mask_cme & mask_sep&maskAR], cmespeed[mask_cme & mask & mask_2016 & mask_sep&maskAR],
                        color=cmap(5), marker='o', s=60, facecolor='none', alpha=0.7)

            ax6.scatter(arearatio[mask & mask_sep1 & mask_2016&maskAR], cmespeed[mask & mask_sep1 & mask_2016&maskAR], color=cmap(1),
                        marker='o',facecolor='none',
                        s=80, alpha=1)
          '''elif i==2:
            maskAR = AR ==2
            ax1.scatter(EM[mask_2016 & mask & mask_cme & mask_sep & mask & maskAR],
                        cmespeed[mask_cme & mask & mask_2016 & mask_sep & maskAR], color=cmap(5), marker='x', s=60, alpha=0.7)
            ax1.scatter(EM[mask & mask_sep1 & mask_2016 & maskAR], cmespeed[mask & mask_sep1 & mask_2016 & maskAR],
                        color=cmap(1), marker='x', s=80, alpha=1)
            ax2.scatter(dur[mask_2016 & mask & mask_cme & mask_sep & maskAR] / 60,
                        cmespeed[mask_2016 & mask & mask_cme & mask_sep&maskAR], color=cmap(5), marker='x', s=60,
                        alpha=0.7)

            ax2.scatter(dur[mask & mask_sep1 & mask_2016 & maskAR] / 60,
                        cmespeed[mask & mask_sep1 & mask_2016 & maskAR], color=cmap(1),
                        marker='x', s=80, alpha=1)
            ax3.scatter(recflux[mask_2016 & mask & mask_cme & mask_sep & maskAR],
                        cmespeed[mask_cme & mask & mask_2016 & mask_sep & maskAR],
                        color=cmap(5), marker='x', s=60, alpha=0.7)
            ax3.scatter(recflux[mask & mask_sep1 & mask_2016 & maskAR], cmespeed[mask & mask_sep1 & mask_2016 & maskAR],
                        color=cmap(1),
                        marker='x',
                        s=80, alpha=1)
            ax4.scatter(Rbarea[mask_2016 & mask & mask_cme & mask_sep & maskAR],
                        cmespeed[mask_cme & mask & mask_2016 & mask_sep & maskAR],
                        color=cmap(5), marker='x', s=60, alpha=0.7)
            ax4.scatter(Rbarea[mask & mask_sep1 & mask_2016&maskAR], cmespeed[mask & mask_sep1 & mask_2016&maskAR], color=cmap(1),
                        marker='x',
                        s=80, alpha=1)
            ax5.scatter(fluxratio[mask_2016 & mask & mask_cme & mask_sep & maskAR],
                        cmespeed[mask_cme & mask & mask_2016 & mask_sep & maskAR],
                        color=cmap(5), marker='x', s=60, alpha=0.7)

            ax5.scatter(fluxratio[mask & mask_sep1 & mask_2016 & maskAR],
                        cmespeed[mask & mask_sep1 & mask_2016 & maskAR], color=cmap(1),
                        marker='x',
                        s=80, alpha=1)
            ax6.scatter(T[mask_2016 & mask & mask_cme & mask_sep & maskAR],
                        cmespeed[mask_cme & mask & mask_2016 & mask_sep & maskAR],
                        color=cmap(5), marker='x', s=60, alpha=0.7)

            ax6.scatter(T[mask & mask_sep1 & mask_2016 & maskAR], cmespeed[mask & mask_sep1 & mask_2016 & maskAR],
                        color=cmap(1),
                        marker='x',
                        s=80, alpha=1)
          elif i==3:
            maskAR = AR == 3
            ax1.scatter(EM[mask_2016 & mask & mask_cme & mask_sep & mask & maskAR],
                        cmespeed[mask_cme & mask & mask_2016 & mask_sep & maskAR], color=cmap(5), marker='^', s=60,
                        facecolor='none', alpha=0.8)
            ax1.scatter(EM[mask & mask_sep1 & mask_2016 & maskAR], cmespeed[mask & mask_sep1 & mask_2016 & maskAR],
                        color=cmap(1), marker='^',facecolor='none', s=80, alpha=0.8)
            ax2.scatter(dur[mask_2016 & mask & mask_cme & mask_sep & maskAR] / 60,
                        cmespeed[mask_2016 & mask & mask_cme & mask_sep&maskAR], color=cmap(5), marker='^', s=60,
                        facecolor='none',
                        alpha=0.7)

            ax2.scatter(dur[mask & mask_sep1 & mask_2016 & maskAR] / 60,
                        cmespeed[mask & mask_sep1 & mask_2016 & maskAR], color=cmap(1), facecolor='none',
                        marker='^', s=80, alpha=1)
            ax3.scatter(recflux[mask_2016 & mask & mask_cme & mask_sep & maskAR],
                        cmespeed[mask_cme & mask & mask_2016 & mask_sep & maskAR],
                        color=cmap(5), marker='^', s=60, facecolor='none', alpha=0.7)
            ax3.scatter(recflux[mask & mask_sep1 & mask_2016 & maskAR], cmespeed[mask & mask_sep1 & mask_2016 & maskAR],
                        color=cmap(1),
                        marker='^',
                        s=80, facecolor='none', alpha=1)
            ax4.scatter(Rbarea[mask_2016 & mask & mask_cme & mask_sep & maskAR],
                        cmespeed[mask_cme & mask & mask_2016 & mask_sep & maskAR],
                        color=cmap(5), marker='^', s=60, facecolor='none', alpha=0.7)
            ax4.scatter(Rbarea[mask & mask_sep1 & mask_2016&maskAR], cmespeed[mask & mask_sep1 & mask_2016&maskAR], color=cmap(1),
                        marker='^', facecolor='none',
                        s=80, alpha=1)
            ax5.scatter(fluxratio[mask_2016 & mask & mask_cme & mask_sep & maskAR],
                        cmespeed[mask_cme & mask & mask_2016 & mask_sep & maskAR],
                        color=cmap(5), marker='^', s=60, facecolor='none', alpha=0.7)

            ax5.scatter(fluxratio[mask & mask_sep1 & mask_2016 & maskAR],
                        cmespeed[mask & mask_sep1 & mask_2016 & maskAR], color=cmap(1),
                        marker='^',facecolor='none',
                        s=80, alpha=1)
            ax6.scatter(T[mask_2016 & mask & mask_cme & mask_sep & maskAR],
                        cmespeed[mask_cme & mask & mask_2016 & mask_sep & maskAR],
                        color=cmap(5), marker='^', s=60, facecolor='none', alpha=0.7)

            ax6.scatter(T[mask & mask_sep1 & mask_2016 & maskAR], cmespeed[mask & mask_sep1 & mask_2016 & maskAR],
                        color=cmap(1),
                        marker='^',facecolor='none',
                        s=80, alpha=1)'''




        '''corr_coefficient, p_value = pearsonr(np.log10(recflux[mask_2016 & mask&mask_cme]),
                                             np.log10(cmespeed[mask_2016 & mask&mask_cme]))
        coefficients = np.polyfit(np.log10(recflux[mask_2016 & mask & mask_cme ]),
                                  np.log10(cmespeed[mask_2016 & mask & mask_cme ]), 1)
        polynomial = np.poly1d(coefficients)
        x_fit = np.linspace(np.log10(recflux[mask_2016 & mask_cme ].min())-0.5,
                            np.log10(recflux[mask_2016 & mask_cme ].max())+0.5, 100)
        y_fit = polynomial(x_fit)
        ax3.plot(10 ** x_fit, 10 ** y_fit, color=amap(1), linestyle='--', alpha=0.8, linewidth=2,
                 label='r={:.2f}'.format(corr_coefficient))
        corr_coefficient, p_value = pearsonr(np.log10(Unsigned[mask_2016 & mask & mask_cme]),
                                             np.log10(cmespeed[mask_2016 & mask & mask_cme]))
        coefficients = np.polyfit(np.log10(Unsigned[mask_2016 & mask & mask_cme]),
                                  np.log10(cmespeed[mask_2016 & mask & mask_cme]), 1)
        polynomial = np.poly1d(coefficients)
        x_fit = np.linspace(np.log10(Unsigned[mask_2016 & mask_cme].min())-0.5,
                            np.log10(Unsigned[mask_2016 & mask_cme].max())+0.5, 100)
        y_fit = polynomial(x_fit)
        ax1.plot(10 ** x_fit, 10 ** y_fit, color=amap(1), linestyle='--', alpha=0.8, linewidth=2,
                 label='r={:.2f}'.format(corr_coefficient))'''

        '''corr_coefficient, p_value = pearsonr(np.log10(recflux[mask_2016 & mask & mask_cme & mask_sep1]),
                                             np.log10(cmespeed[mask_2016 & mask & mask_cme & mask_sep1]))
        coefficients = np.polyfit(np.log10(recflux[mask_2016 & mask & mask_cme & mask_sep1]),
                                  np.log10(cmespeed[mask_2016 & mask & mask_cme & mask_sep1]), 1)
        polynomial = np.poly1d(coefficients)
        x_fit = np.linspace(np.log10(recflux[mask_2016 & mask_cme & mask].min()),
                            np.log10(recflux[mask_2016 & mask_cme & mask].max()), 100)
        y_fit = polynomial(x_fit)
        ax3.plot(10 ** x_fit, 10 ** y_fit, color=amap(4), linestyle='-', alpha=0.3, linewidth=1.4,
                 label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))'''



        '''corr_coefficient, p_value = pearsonr(np.log10(Rbarea[mask_2016 & mask & mask_cme ]),
                                             np.log10(cmespeed[mask_2016 & mask & mask_cme ]))
        coefficients = np.polyfit(np.log10(Rbarea[mask_2016 & mask & mask_cme ]),
                                  np.log10(cmespeed[mask_2016 & mask & mask_cme ]), 1)
        polynomial = np.poly1d(coefficients)
        x_fit = np.linspace(np.log10(Rbarea[mask_2016 & mask_cme ].min())-0.5,
                            np.log10(Rbarea[mask_2016 & mask_cme ].max())+0.5, 100)
        y_fit = polynomial(x_fit)
        ax4.plot(10 ** x_fit, 10 ** y_fit, color=amap(1), linestyle='--', alpha=0.8, linewidth=2,
                 label='r={:.2f}'.format(corr_coefficient))'''

        '''corr_coefficient, p_value = pearsonr(np.log10(Rbarea[mask_2016 & mask & mask_cme & mask_sep1]),
                                             np.log10(cmespeed[mask_2016 & mask & mask_cme & mask_sep1]))
        coefficients = np.polyfit(np.log10(Rbarea[mask_2016 & mask & mask_cme & mask_sep1]),
                                  np.log10(cmespeed[mask_2016 & mask & mask_cme & mask_sep1]), 1)
        polynomial = np.poly1d(coefficients)
        x_fit = np.linspace(np.log10(Rbarea[mask_2016 & mask_cme & mask].min()),
                            np.log10(Rbarea[mask_2016 & mask_cme & mask].max()), 100)
        y_fit = polynomial(x_fit)
        ax4.plot(10 ** x_fit, 10 ** y_fit, color=amap(4), linestyle='-', alpha=0.3, linewidth=1.4,
                 label='r={:.2f}-Halo(None SEP)'.format(corr_coefficient))'''








        for i  in AR.unique():
          if i==1:
            maskAR= AR != 0
            a1.scatter(Unsigned[mask_2016 & mask&mask_cme&mask_sep&mask&maskAR], flux[mask_cme & mask&mask_2016&mask_sep&maskAR], color=cmap(5), marker='o',s=60,facecolor='none',alpha=0.7)
            a1.scatter(Unsigned[mask&mask_sep1&mask_2016&maskAR],flux[mask&mask_sep1&mask_2016&maskAR],color=cmap(1),marker='o',s=80,alpha=1,facecolor='none')
            a2.scatter(ARarea[mask_2016 & mask & mask_cme & mask_sep&maskAR],
                        flux[mask_2016 & mask & mask_cme & mask_sep&maskAR], color=cmap(5), marker='o', s=60,
                        facecolor='none',
                        alpha=0.7)

            a2.scatter(ARarea[mask & mask_sep1 & mask_2016&maskAR], flux[mask & mask_sep1 & mask_2016&maskAR], color=cmap(1),facecolor='none',
                        marker='o', s=80, alpha=1)
            a3.scatter(recflux[mask_2016 & mask & mask_cme & mask_sep&maskAR],
                        flux[mask_cme & mask & mask_2016 & mask_sep&maskAR],
                        color=cmap(5), marker='o', s=60, facecolor='none', alpha=0.7)
            a3.scatter(recflux[mask & mask_sep1 & mask_2016&maskAR], flux[mask & mask_sep1 & mask_2016&maskAR], color=cmap(1),
                        marker='o',
                        s=80, facecolor='none', alpha=1)
            a4.scatter(Rbarea[mask_2016 & mask & mask_cme & mask_sep&maskAR],
                        flux[mask_cme & mask & mask_2016 & mask_sep&maskAR],
                        color=cmap(5), marker='o', s=60, facecolor='none', alpha=0.7)
            a4.scatter(Rbarea[mask & mask_sep1 & mask_2016&maskAR], flux[mask & mask_sep1 & mask_2016&maskAR], color=cmap(1),
                        marker='o',facecolor='none',
                        s=80, alpha=1)
            a5.scatter(fluxratio[mask_2016 & mask & mask_cme & mask_sep&maskAR],
                        flux[mask_cme & mask & mask_2016 & mask_sep&maskAR],
                        color=cmap(5), marker='o', s=60, facecolor='none', alpha=0.7)

            a5.scatter(fluxratio[mask & mask_sep1 & mask_2016&maskAR], flux[mask & mask_sep1 & mask_2016&maskAR], color=cmap(1),
                        marker='o',facecolor='none',
                        s=80, alpha=1)
            a6.scatter(arearatio[mask_2016 & mask & mask_cme & mask_sep&maskAR], flux[mask_cme & mask & mask_2016 & mask_sep&maskAR],
                        color=cmap(5), marker='o', s=60, facecolor='none', alpha=0.7)

            a6.scatter(arearatio[mask & mask_sep1 & mask_2016&maskAR], flux[mask & mask_sep1 & mask_2016&maskAR], color=cmap(1),
                        marker='o',facecolor='none',
                        s=80, alpha=1)
          '''elif i==2:
            maskAR = AR ==2
            a1.scatter(EM[mask_2016 & mask & mask_cme & mask_sep & mask & maskAR],
                        flux[mask_cme & mask & mask_2016 & mask_sep & maskAR], color=cmap(5), marker='x', s=60, alpha=0.7)
            a1.scatter(EM[mask & mask_sep1 & mask_2016 & maskAR], flux[mask & mask_sep1 & mask_2016 & maskAR],
                        color=cmap(1), marker='x', s=80, alpha=1)
            a2.scatter(dur[mask_2016 & mask & mask_cme & mask_sep & maskAR] / 60,
                        flux[mask_2016 & mask & mask_cme & mask_sep&maskAR], color=cmap(5), marker='x', s=60,
                        alpha=0.7)

            a2.scatter(dur[mask & mask_sep1 & mask_2016 & maskAR] / 60,
                        flux[mask & mask_sep1 & mask_2016 & maskAR], color=cmap(1),
                        marker='x', s=80, alpha=1)
            a3.scatter(recflux[mask_2016 & mask & mask_cme & mask_sep & maskAR],
                        flux[mask_cme & mask & mask_2016 & mask_sep & maskAR],
                        color=cmap(5), marker='x', s=60, alpha=0.7)
            a3.scatter(recflux[mask & mask_sep1 & mask_2016 & maskAR], flux[mask & mask_sep1 & mask_2016 & maskAR],
                        color=cmap(1),
                        marker='x',
                        s=80, alpha=1)
            a4.scatter(Rbarea[mask_2016 & mask & mask_cme & mask_sep & maskAR],
                        flux[mask_cme & mask & mask_2016 & mask_sep & maskAR],
                        color=cmap(5), marker='x', s=60, alpha=0.7)
            a4.scatter(Rbarea[mask & mask_sep1 & mask_2016&maskAR], flux[mask & mask_sep1 & mask_2016&maskAR], color=cmap(1),
                        marker='x',
                        s=80, alpha=1)
            a5.scatter(fluxratio[mask_2016 & mask & mask_cme & mask_sep & maskAR],
                        flux[mask_cme & mask & mask_2016 & mask_sep & maskAR],
                        color=cmap(5), marker='x', s=60, alpha=0.7)

            a5.scatter(fluxratio[mask & mask_sep1 & mask_2016 & maskAR],
                        flux[mask & mask_sep1 & mask_2016 & maskAR], color=cmap(1),
                        marker='x',
                        s=80, alpha=1)
            a6.scatter(T[mask_2016 & mask & mask_cme & mask_sep & maskAR],
                        flux[mask_cme & mask & mask_2016 & mask_sep & maskAR],
                        color=cmap(5), marker='x', s=60, alpha=0.7)

            a6.scatter(T[mask & mask_sep1 & mask_2016 & maskAR], flux[mask & mask_sep1 & mask_2016 & maskAR],
                        color=cmap(1),
                        marker='x',
                        s=80, alpha=1)
          elif i==3:
            maskAR = AR == 3
            a1.scatter(EM[mask_2016 & mask & mask_cme & mask_sep & mask & maskAR],
                        flux[mask_cme & mask & mask_2016 & mask_sep & maskAR], color=cmap(5), marker='^', s=60,
                        facecolor='none', alpha=0.8)
            a1.scatter(EM[mask & mask_sep1 & mask_2016 & maskAR], flux[mask & mask_sep1 & mask_2016 & maskAR],
                        color=cmap(1), marker='^',facecolor='none', s=80, alpha=0.8)
            a2.scatter(dur[mask_2016 & mask & mask_cme & mask_sep & maskAR] / 60,
                        flux[mask_2016 & mask & mask_cme & mask_sep&maskAR], color=cmap(5), marker='^', s=60,
                        facecolor='none',
                        alpha=0.7)

            a2.scatter(dur[mask & mask_sep1 & mask_2016 & maskAR] / 60,
                        flux[mask & mask_sep1 & mask_2016 & maskAR], color=cmap(1), facecolor='none',
                        marker='^', s=80, alpha=1)
            a3.scatter(recflux[mask_2016 & mask & mask_cme & mask_sep & maskAR],
                        flux[mask_cme & mask & mask_2016 & mask_sep & maskAR],
                        color=cmap(5), marker='^', s=60, facecolor='none', alpha=0.7)
            a3.scatter(recflux[mask & mask_sep1 & mask_2016 & maskAR], flux[mask & mask_sep1 & mask_2016 & maskAR],
                        color=cmap(1),
                        marker='^',
                        s=80, facecolor='none', alpha=1)
            a4.scatter(Rbarea[mask_2016 & mask & mask_cme & mask_sep & maskAR],
                        flux[mask_cme & mask & mask_2016 & mask_sep & maskAR],
                        color=cmap(5), marker='^', s=60, facecolor='none', alpha=0.7)
            a4.scatter(Rbarea[mask & mask_sep1 & mask_2016&maskAR], flux[mask & mask_sep1 & mask_2016&maskAR], color=cmap(1),
                        marker='^', facecolor='none',
                        s=80, alpha=1)
            a5.scatter(fluxratio[mask_2016 & mask & mask_cme & mask_sep & maskAR],
                        flux[mask_cme & mask & mask_2016 & mask_sep & maskAR],
                        color=cmap(5), marker='^', s=60, facecolor='none', alpha=0.7)

            a5.scatter(fluxratio[mask & mask_sep1 & mask_2016 & maskAR],
                        flux[mask & mask_sep1 & mask_2016 & maskAR], color=cmap(1),
                        marker='^',facecolor='none',
                        s=80, alpha=1)
            a6.scatter(T[mask_2016 & mask & mask_cme & mask_sep & maskAR],
                        flux[mask_cme & mask & mask_2016 & mask_sep & maskAR],
                        color=cmap(5), marker='^', s=60, facecolor='none', alpha=0.7)

            a6.scatter(T[mask & mask_sep1 & mask_2016 & maskAR], flux[mask & mask_sep1 & mask_2016 & maskAR],
                        color=cmap(1),
                        marker='^',facecolor='none',
                        s=80, alpha=1)'''



        '''corr_coefficient, p_value = pearsonr(np.log10(ARarea[mask_2016 & mask & mask_cme ]),
                                             np.log10(cmespeed[mask_2016 & mask & mask_cme]))
        coefficients = np.polyfit(np.log10(ARarea[mask_2016 & mask & mask_cme ]),
                                  np.log10(cmespeed[mask_2016 & mask & mask_cme ]), 1)
        polynomial = np.poly1d(coefficients)
        x_fit = np.linspace(np.log10(cmespeed[mask_2016 & mask_cme ].min()),
                            np.log10(cmespeed[mask_2016 & mask_cme ].max()), 100)
        y_fit = polynomial(x_fit)
        ax2.plot(10 ** x_fit, 10 ** y_fit, color=amap(1), linestyle='--', alpha=0.8, linewidth=2,
                 label='r={:.2f}'.format(corr_coefficient))'''
        '''corr_coefficient, p_value = pearsonr(np.log10(EM[mask_2016 & mask & mask_cme & mask_sep1]),
                                             np.log10(flux[mask_2016 & mask & mask_cme & mask_sep1]))
        coefficients = np.polyfit(np.log10(EM[mask_2016 & mask & mask_cme & mask_sep1]),
                                  np.log10(flux[mask_2016 & mask & mask_cme & mask_sep1]), 1)
        polynomial = np.poly1d(coefficients)
        y_fit = polynomial(x_fit)
        a1.plot(10 ** x_fit, 10 ** y_fit, color=amap(4), linestyle='-', alpha=0.3, linewidth=1.4,
                label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))'''

        '''corr_coefficient, p_value = pearsonr(np.log10(recflux[mask_2016 & mask & mask_cme]),
                                             np.log10(flux[mask_2016 & mask & mask_cme ]))
        coefficients = np.polyfit(np.log10(recflux[mask_2016 & mask & mask_cme ]),
                                  np.log10(flux[mask_2016 & mask & mask_cme ]), 1)
        polynomial = np.poly1d(coefficients)
        x_fit = np.linspace(np.log10(recflux[mask_2016 & mask_cme ].min()),
                            np.log10(recflux[mask_2016 & mask_cme ].max())+0.5, 100)
        y_fit = polynomial(x_fit)
        a3.plot(10 ** x_fit, 10 ** y_fit, color=amap(1), linestyle='--', alpha=0.8, linewidth=2,
                label='r={:.2f}'.format(corr_coefficient))'''

        '''corr_coefficient, p_value = pearsonr(np.log10(recflux[mask_2016 & mask & mask_cme & mask_sep1]),
                                             np.log10(flux[mask_2016 & mask & mask_cme & mask_sep1]))
        coefficients = np.polyfit(np.log10(recflux[mask_2016 & mask & mask_cme & mask_sep1]),
                                  np.log10(flux[mask_2016 & mask & mask_cme & mask_sep1]), 1)
        polynomial = np.poly1d(coefficients)
        y_fit = polynomial(x_fit)
        a3.plot(10 ** x_fit, 10 ** y_fit, color=amap(4), linestyle='-', alpha=0.3, linewidth=1.4,
                label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))'''

        '''corr_coefficient, p_value = pearsonr(np.log10(Rbarea[mask_2016 & mask & mask_cme ]),
                                             np.log10(flux[mask_2016 & mask & mask_cme ]))
        coefficients = np.polyfit(np.log10(Rbarea[mask_2016 & mask & mask_cme ]),
                                  np.log10(flux[mask_2016 & mask & mask_cme ]), 1)
        polynomial = np.poly1d(coefficients)
        x_fit = np.linspace(np.log10(Rbarea[mask_2016 & mask_cme ].min()),
                            np.log10(Rbarea[mask_2016 & mask_cme ].max())+2, 100)
        y_fit = polynomial(x_fit)
        a4.plot(10 ** x_fit, 10 ** y_fit, color=amap(1), linestyle='--', alpha=0.8, linewidth=2,
                label='r={:.2f}'.format(corr_coefficient))'''

        '''corr_coefficient, p_value = pearsonr(np.log10(Rbarea[mask_2016 & mask & mask_cme & mask_sep1]),
                                             np.log10(flux[mask_2016 & mask & mask_cme & mask_sep1]))
        coefficients = np.polyfit(np.log10(Rbarea[mask_2016 & mask & mask_cme & mask_sep1]),
                                  np.log10(flux[mask_2016 & mask & mask_cme & mask_sep1]), 1)
        polynomial = np.poly1d(coefficients)
        y_fit = polynomial(x_fit)
        a4.plot(10 ** x_fit, 10 ** y_fit, color=amap(4), linestyle='-', alpha=0.3, linewidth=1.4,
                label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))'''


        '''corr_coefficient, p_value = pearsonr(fluxratio[mask_2016 & mask & mask_cme ],
                                             np.log10(flux[mask_2016 & mask & mask_cme]))
        coefficients = np.polyfit(fluxratio[mask_2016 & mask & mask_cme],
                                  np.log10(flux[mask_2016 & mask & mask_cme]), 1)
        polynomial = np.poly1d(coefficients)
        x_fit = np.linspace(fluxratio[mask_2016 & mask_cme].min()-5,
                            fluxratio[mask_2016 & mask_cme].max()+5, 100)
        y_fit = polynomial(x_fit)
        a5.plot( x_fit, 10 ** y_fit, color=amap(1), linestyle='--', alpha=0.8, linewidth=2,
                label='r={:.2f}'.format(corr_coefficient))'''

        '''corr_coefficient, p_value = pearsonr(fluxratio[mask_2016 & mask & mask_cme & mask_sep1],
                                             np.log10(flux[mask_2016 & mask & mask_cme & mask_sep1]))
        coefficients = np.polyfit(fluxratio[mask_2016 & mask & mask_cme & mask_sep1],
                                  np.log10(flux[mask_2016 & mask & mask_cme & mask_sep1]), 1)
        polynomial = np.poly1d(coefficients)
        y_fit = polynomial(x_fit)
        a5.plot( x_fit, 10 ** y_fit, color=amap(4), linestyle='-', alpha=0.3, linewidth=1.4,
                label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))'''

        '''corr_coefficient, p_value = pearsonr(arearatio[mask_2016 & mask & mask_cme ],
                                             np.log10(flux[mask_2016 & mask & mask_cme ]))
        coefficients = np.polyfit(arearatio[mask_2016 & mask & mask_cme ],
                                  np.log10(flux[mask_2016 & mask & mask_cme ]), 1)
        polynomial = np.poly1d(coefficients)
        x_fit = np.linspace(arearatio[mask_2016 & mask_cme ].min()-5,
                            arearatio[mask_2016 & mask_cme ].max()+10, 100)
        y_fit = polynomial(x_fit)
        a6.plot(x_fit, 10 ** y_fit, color=amap(1), linestyle='--', alpha=0.8, linewidth=2,
                label='r={:.2f}'.format(corr_coefficient))'''

        '''corr_coefficient, p_value = pearsonr(T[mask_2016 & mask & mask_cme & mask_sep1],
                                             np.log10(flux[mask_2016 & mask & mask_cme & mask_sep1]))
        coefficients = np.polyfit(T[mask_2016 & mask & mask_cme & mask_sep1],
                                  np.log10(flux[mask_2016 & mask & mask_cme & mask_sep1]), 1)
        polynomial = np.poly1d(coefficients)
        y_fit = polynomial(x_fit)
        a6.plot(x_fit, 10 ** y_fit, color=amap(4), linestyle='-', alpha=0.3, linewidth=1.4,
                label='r={:.2f}-Halo(SEP)'.format(corr_coefficient))'''


ax1.set_xlabel('$\Phi_{AR}$ [Mx]',fontsize=20)
ax1.set_ylabel('$CME\ speed$ [km s$^{-1}$]',fontsize=20)
ax1.set_xscale('log')
ax1.text(0.01 ,1.01, r'$(a)$',transform=ax1.transAxes,color='black',fontsize=20)
ax1.set_yscale('log')
ax1.set_ylim(10**(2.45),10**(3.55))
ax1.set_yticks([10**(2.5),10**(3.0),10**(3.5)])
ax1.set_xlim(8e21,10e22)
a1.set_xlim(8e21,10e22)
ax1.set_yticklabels(['$10^{2.5}$','$10^{3.0}$','$10^{3.5}$'])
ax1.legend(fontsize=10)


ax2.set_xlabel('$S_{AR}$ [cm$^{2}$]',fontsize=20)
ax2.set_yscale('log')
ax2.set_xscale('log')
ax2.text(0.01 ,1.01, r'$(b)$',transform=ax2.transAxes,color='black',fontsize=20)
ax2.set_ylim(10**(2.45),10**(3.55))
ax2.set_yticks([10**(2.5),10**(3.0),10**(3.5)])
ax2.set_xlim(10**(19.4),10**(20.5))
a2.set_xlim(10**(19.4),10**(20.5))
ax2.set_yticklabels(['$10^{2.5}$','$10^{3.0}$','$10^{3.5}$'])


ax3.plot(np.linspace(0,1e30,100),np.linspace(0,1e30,100)*0+900,linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
ax3.plot(np.linspace(0,1e4,100)*0+10**(21.55),np.linspace(0,1e4,100),linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
ax3.text(0.01 ,1.01, r'$(c)$',transform=ax3.transAxes,color='black',fontsize=20)
ax3.set_xlabel('$\Delta\Phi_{ribbon}$ [Mx]',fontsize=20)
ax3.set_xscale('log')
ax3.set_yscale('log')
ax3.set_xlim(10**(20.9),10**(22.9))
a3.set_xlim(10**(20.9),10**(22.9))
ax3.set_ylim(10**(2.45),10**(3.55))
ax3.text(10 ** (21.6), 10 ** (2.48), r'$x$ =$3.5\times10^{21}$', fontsize=13,color=smap(1))
ax3.text(10 ** (21), 10 ** (3), r'$y$ = {:.1f}'.format(900), fontsize=13,color=smap(1))
ax3.set_yticks([10**(2.5),10**(3.0),10**(3.5)])
ax3.set_yticklabels(['$10^{2.5}$','$10^{3.0}$','$10^{3.5}$'])


ax4.plot(np.linspace(0,1e22,100),np.linspace(0,1e22,100)*0+900,linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
ax4.plot(np.linspace(0,1e4,100)*0+9e18,np.linspace(0,1e4,100),linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
ax4.set_xlabel('$S_{ribbon}$ [cm$^{-2}$]',fontsize=20)
ax4.text(0.01 ,1.01, r'$(d)$',transform=ax4.transAxes,color='black',fontsize=20)
ax4.set_xscale('log')
ax4.set_yscale('log')
ax4.set_ylabel('$CME\ speed$ [km s$^{-1}$]',fontsize=20)
ax4.set_xlim(10**(18.2),10**(19.9))
a4.set_xlim(10**(18.2),10**(19.9))
ax4.set_ylim(10**(2.45),10**(3.55))
ax4.set_yticks([10**(2.5),10**(3.0),10**(3.5)])
ax4.text(10 ** (19), 10 ** (2.48), r'$x$=$9\times10^{18}$', fontsize=13,color=smap(1))
ax4.text(10 ** (18.25), 10 ** (2.96), r'$y$ = {:.1f}'.format(900), fontsize=13,color=smap(1))
ax4.set_yticklabels(['$10^{2.5}$','$10^{3.0}$','$10^{3.5}$'])



ax5.set_xlabel('$R_{\Phi}$ [%]',fontsize=20)
ax5.set_yscale('log')
ax5.set_xlim(0,40)
a5.set_xlim(0,40)
ax5.text(0.01 ,1.01, r'$(e)$',transform=ax5.transAxes,color='black',fontsize=20)
ax5.set_ylim(10**(2.45),10**(3.55))
ax5.set_yticks([10**(2.5),10**(3.0),10**(3.5)])
ax5.set_yticklabels(['$10^{2.5}$','$10^{3.0}$','$10^{3.5}$'])


#ax6.plot(np.linspace(0,1e22,100),np.linspace(0,1e22,100)*0+900,linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
#ax6.plot(np.linspace(0,1e4,100)*0+16,np.linspace(0,1e4,100),linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
#ax6.set_xlim(4,30)
ax6.text(0.01 ,1.01, r'$(f)$',transform=ax6.transAxes,color='black',fontsize=20)
ax6.set_ylim(10**(2.45),10**(3.55))
#ax6.text(17, 10 ** (2.48), r'$x = 16$', fontsize=13,color=smap(1))
#ax6.text(5 , 10 ** (2.81), '$y$ = {:.1f}'.format(900), fontsize=13,color=smap(1))
ax6.set_xlabel('$R_{S}$ [%]',fontsize=20)
ax6.set_yscale('log')
ax6.set_xlim(0,40)
a6.set_xlim(0,40)
ax6.set_ylim(10**(2.45),10**(3.55))
ax6.set_yticks([10**(2.5),10**(3.0),10**(3.5)])
ax6.set_yticklabels(['$10^{2.5}$','$10^{3.0}$','$10^{3.5}$'])


a1.set_xlabel('$\Phi_{AR}$ [Mx]',fontsize=20)
a1.set_xscale('log')
a1.text(0.01 ,1.01, r'$(a)$',transform=a1.transAxes,color='black',fontsize=20)
a1.set_yscale('log')
a1.set_ylim(10**(-5.5),10**(-3))
a1.set_yticks([10**(-5),10**(-4),10**(-3)])
a1.set_ylabel('$F_{sxr}$ [W/m$^{2}$]',fontsize=20)



a2.set_xlabel('$S_{AR}$ [cm$^{2}$]',fontsize=20)
a2.set_yscale('log')
a2.set_xscale('log')

a2.set_ylim(10**(-5.5),10**(-3))
a2.set_yticks([10**(-5),10**(-4),10**(-3)])
a2.text(0.01 ,1.01, r'$(b)$',transform=a2.transAxes,color='black',fontsize=20)




a3.set_xlabel('$\Delta\Phi_{ribbon}$ [Mx]',fontsize=20)
a3.set_xscale('log')
a3.set_yscale('log')

a3.set_ylim(10**(-5.5),10**(-3))
a3.set_yticks([10**(-5),10**(-4),10**(-3)])
a3.text(0.01 ,1.01, r'$(c)$',transform=a3.transAxes,color='black',fontsize=20)
a3.legend(fontsize=10)



a4.set_xlabel('$S_{ribbon}$ [cm$^{-2}$]',fontsize=20)
a4.set_xscale('log')
a4.text(0.01 ,1.01, r'$(d)$',transform=a4.transAxes,color='black',fontsize=20)

a4.set_ylim(10**(-5.5),10**(-3))
a4.set_yticks([10**(-5),10**(-4),10**(-3)])
a4.set_yscale('log')

a4.set_ylabel('$F_{sxr}$ [W m$^{2}$]',fontsize=20)
a4.legend(fontsize=10,loc='upper left')


a5.set_xlabel('$R_{\Phi}$ [%]',fontsize=20)
a5.set_yscale('log')
a5.set_ylim(10**(-5.5),10**(-3))

a5.set_yticks([10**(-5),10**(-4),10**(-3)])
a5.text(0.01 ,1.01, r'$(e)$',transform=a5.transAxes,color='black',fontsize=20)
a5.legend(fontsize=10)


a6.set_xlabel('$R_{S}$ [%]',fontsize=20)
a6.set_yscale('log')

a6.set_ylim(10**(-5.5),10**(-3))
a6.set_yticks([10**(-5),10**(-4),10**(-3)])
a6.text(0.01 ,1.01, r'$(f)$',transform=a6.transAxes,color='black',fontsize=20)
a6.legend(fontsize=10)

a3.tick_params(axis='both', labelsize=20)
a2.tick_params(axis='both', labelsize=20)
a1.tick_params(axis='both', labelsize=20)
a4.tick_params(axis='both', labelsize=20)
a6.tick_params(axis='both', labelsize=20)
a5.tick_params(axis='both', labelsize=20)

ax3.tick_params(axis='both', labelsize=20)
ax2.tick_params(axis='both', labelsize=20)
ax1.tick_params(axis='both', labelsize=20)
ax4.tick_params(axis='both', labelsize=20)
ax6.tick_params(axis='both', labelsize=20)
ax5.tick_params(axis='both', labelsize=20)


a1.scatter([],[],marker='o',s=60,alpha=0.7,color=cmap(5),label='Halo (No SEP)',facecolor='none')
a1.scatter([],[],marker='o',s=60,alpha=1,color=cmap(1),label='Halo (SEP)',facecolor='none')
ax1.scatter([],[],marker='o',s=60,alpha=0.7,color=cmap(5),label='Halo (No SEP)',facecolor='none')
ax1.scatter([],[],marker='o',s=60,alpha=1,color=cmap(1),label='Halo (SEP)',facecolor='none')

a1.legend(fontsize=13)
ax1.legend(fontsize=14)


plt.subplots_adjust(hspace=0.32)
plt.show()