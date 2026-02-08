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

df1 = pd.read_excel('/Users/duan/Desktop/sep/Finalfig/SolarErupDB_Kazachenko2023_V3_back.xlsx')
df2 = pd.read_excel('/Users/duan/Desktop/sep/Finalfig/Halo(none sep).xlsx')
# 定义速度的范围和标签
bins = [0, 359, float('inf')]
labels = [1, 2]

# 使用 pd.cut() 进行分类
width = df1['width(deg)']
halocme=df2['cmespeed']
haloflux=df2['flux']
halolon=df2['lon']
halolat=df2['lat']
df3 = pd.read_excel('/Users/duan/Desktop/sep/class_c.xlsx', sheet_name='Sheet1')
df4 = pd.read_excel('/Users/duan/Desktop/sep/class_m.xlsx', sheet_name='Sheet1')
df5 = pd.read_excel('/Users/duan/Desktop/sep/class_x.xlsx', sheet_name='Sheet1')
flux3 = df3['Flux']
flux4 = df4['Flux']
flux5 = df5['Flux']
speed3=df3['CMEspeed(km/s)']
speed4=df4['CMEspeed(km/s)']
speed5=df5['CMEspeed(km/s)']
lon3=df3['lon']
lon4=df4['lon']
lon5=df5['lon']
lat3=df3['lat']
lat4=df4['lat']
lat5=df5['lat']
flux_data_array = pd.concat([flux3, flux4, flux5])
speed_data_array = np.concatenate([speed3, speed4, speed5])
latarray=np.concatenate([lat3, lat4, lat5])
lonarray=np.concatenate([lon3, lon4, lon5])


fig= plt.figure(figsize=(10, 8))
'''ax1 = fig.add_subplot(221)
ax2 = fig.add_subplot(222)'''
#ax3 = fig.add_subplot(111)
ax4 = fig.add_subplot(111)
'''corr_coefficient, p_value = pearsonr(np.log10(haloflux),np.log10(halocme))

coefficients = np.polyfit(np.log10(haloflux),
                                np.log10(halocme), 1)
polynomial = np.poly1d(coefficients)
x_fit = np.linspace(np.log10(haloflux).min(),np.log10(haloflux).max(), 100)
y_fit = polynomial(x_fit)
ax1.plot(10 ** x_fit, 10 ** y_fit, color=amap(4), linestyle='--', alpha=1, linewidth=1.7,
              label='r={:.2f}-Halo (No SEP)'.format(corr_coefficient))
corr_coefficient, p_value = pearsonr(np.log10(flux_data_array),np.log10(speed_data_array))

coefficients = np.polyfit(np.log10(flux_data_array),
                                np.log10(speed_data_array), 1)
polynomial = np.poly1d(coefficients)
x_fit = np.linspace(np.log10(flux_data_array).min(),np.log10(flux_data_array).max(), 100)
y_fit = polynomial(x_fit)
ax1.plot(10 ** x_fit, 10 ** y_fit, color=amap(4), linestyle='-', alpha=1, linewidth=1.7,
              label='r={:.2f}-Halo (SEP)'.format(corr_coefficient))
print(len(haloflux),len(flux_data_array))
ax1.scatter(haloflux,halocme,color=cmap(5),marker='o',facecolor='none',s=100,alpha=0.7)
ax1.scatter([],[],marker='o',s=60,alpha=0.7,color=cmap(5),label='Halo (No SEP)',facecolor='none')
ax1.scatter([],[],marker='o',s=60,alpha=1,color=cmap(1),label='Halo (SEP)',facecolor='none')
ax1.scatter(flux_data_array, speed_data_array, color=cmap(1), marker='o', s=100,alpha=1,facecolor='none')
ax2.scatter(halolon,halolat,color=cmap(5),marker='o',facecolor='none',s=100,alpha=0.7)
ax2.scatter(lonarray,latarray,color=cmap(1),marker='o',s=100,alpha=1,facecolor='none')'''
'''num_bins = 10
bin_width = (np.log10(halocme.max()) - np.log10(halocme.min())) / num_bins
bins0 = np.arange(np.log10(halocme.min()), np.log10(halocme.max()) + bin_width, bin_width)
hist, bin_edges = np.histogram(np.log10(halocme), bins=bins0)
hist1, bin_edges1 = np.histogram(np.log10(speed_data_array), bins=bins0)
ax3.bar(bin_edges[:-1], 100*hist/131, width=bin_width, align='edge', color=cmap(5), alpha=0.5, label='Halo (No SEP) N=131',facecolor='none',edgecolor=cmap(5),hatch='//')
ax3.bar(bin_edges1[:-1], 100*hist1/41, width=bin_width, align='edge', color=cmap(1), alpha=1, label='Halo (SEP) N=41',facecolor='none',edgecolor=cmap(1))
ax3.plot(np.linspace(0, 100) * 0 + np.log10(halocme).mean(), np.linspace(0, 100), color=cmap(5),alpha=0.8,linestyle='--')
ax3.plot(np.linspace(0, 100) * 0 + np.log10(speed_data_array).mean(), np.linspace(0, 100), color=cmap(1),alpha=0.8,linestyle='--')'''
num_bins = 10
bin_width = (np.log10(haloflux.max()) - np.log10(haloflux.min())) / num_bins
bins0 = np.arange(np.log10(haloflux.min()), np.log10(haloflux.max()) + bin_width, bin_width)
hist, bin_edges = np.histogram(np.log10(haloflux), bins=bins0)
hist1, bin_edges1 = np.histogram(np.log10(flux_data_array), bins=bins0)
ax4.bar(bin_edges[:-1], 100*hist/131, width=bin_width, align='edge', color=cmap(5), alpha=0.5, label='Halo (No SEP) N=131',facecolor='none',edgecolor=cmap(5),hatch='//')
ax4.bar(bin_edges1[:-1], 100*hist1/41, width=bin_width, align='edge', color=cmap(1), alpha=1, label='Halo (SEP) N=41',facecolor='none',edgecolor=cmap(1))
ax4.plot(np.linspace(0, 100) * 0 + np.log10(haloflux).mean(), np.linspace(0, 100), color=cmap(5),alpha=0.8,linestyle='--',)
ax4.plot(np.linspace(0, 100) * 0 + np.log10(flux_data_array).mean(), np.linspace(0, 100), color=cmap(1),alpha=0.8,linestyle='--')
'''ax1.plot(np.linspace(0,1e30,100),np.linspace(0,1e30,100)*0+900,linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
ax1.plot(np.linspace(0,1e4,100)*0+9e-6,np.linspace(0,1e4,100),linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
ax1.set_xscale('log')
ax1.set_yscale('log')
ax1.text(0.01 ,1.01, r'$(a)$',transform=ax1.transAxes,color='black',fontsize=25)
ax1.set_ylabel('$CME\ speed$ [km s$^{-1}$]',fontsize=20)
ax1.set_xlabel('$F_{sxr}$ [W m$^{-2}$]',fontsize=20)
ax1.text(10 ** (-4.9), 10 ** (2.42), r'$x = C\ 9.0$', fontsize=13,color=smap(1))
ax1.text(10 ** (-6.0), 10 ** (3.02), r'$y$ = {:.1f}'.format(900), fontsize=13,color=smap(1))
ax1.set_ylim(10**(2.4),10**(3.6))
ax1.set_xlim(10**(-6.1),10**(-2.9))
ax1.set_yticks([10**(2.5),10**(3.0),10**(3.5)])
ax1.set_yticklabels(['$10^{2.5}$','$10^{3.0}$','$10^{3.5}$'])
ax1.legend(loc='upper left',fontsize=13)
ax2.set_xlabel('$Longtitude$ [Deg]',fontsize=20)
ax2.set_ylabel('$Latitude$ [Deg]',fontsize=20)
ax2.text(0.01 ,1.01, r'$(b)$',transform=ax2.transAxes,color='black',fontsize=25)'''

'''ax3.set_ylim(0,50)
ax3.set_xticks([2.4,2.8,3.2])
ax3.set_xticklabels(['$10^{2.4}$','$10^{2.8}$','$10^{3.2}$'])
ax3.tick_params(axis='both', labelsize=20)
ax3.grid(True, axis='y',linestyle='-', alpha=0.3)
ax3.set_ylabel('Count Rate[%]',fontsize=20)
ax3.set_xlabel('$CME\ speed$ [km s$^{-1}$]',fontsize=20)
ax3.text(0.01 ,1.01, r'$(c)$',transform=ax3.transAxes,color='black',fontsize=25)
mean1=np.log10(halocme).mean()
mean2=np.log10(speed_data_array).mean()
ax3.text(2.6, 42, '$V_{mean}$ = 790', fontsize=13,color=cmap(5))
ax3.text(3.18, 42, '$V_{mean}$ = 1340', fontsize=13,color=cmap(1))'''

ax4.set_xticks([-6,-5,-4,-3])
ax4.set_xticklabels(['$10^{-6}$','$10^{-5}$','$10^{-4}$','$10^{-3}$'])
ax4.set_ylabel('Count Rate [%]',fontsize=20)
ax4.text(0.01 ,1.01, r'$(d)$',transform=ax4.transAxes,color='black',fontsize=25)
ax4.set_xlabel('$F_{sxr}$ [W m$^{-2}$]',fontsize=20)
ax4.text(-5.6, 42, '$F_{sxr}=M\ 1.0$', fontsize=13,color=cmap(5))
ax4.text(-4.2, 42, '$F_{sxr}'+'=M\ 5.0$', fontsize=13,color=cmap(1))
ax4.set_ylim(0,50)
ax4.tick_params(axis='both', labelsize=20)
'''ax2.tick_params(axis='both', labelsize=20)
ax1.tick_params(axis='both', labelsize=20)

ax1.grid(True, linestyle='-', alpha=0.3)
ax2.grid(True, linestyle='-', alpha=0.3)

ax4.grid(True, axis='y',linestyle='-', alpha=0.3)
plt.show()'''



plt.show()