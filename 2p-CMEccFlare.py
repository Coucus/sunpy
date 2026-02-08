import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import matplotlib as mpl
from scipy.stats import pearsonr
cmap = mpl.colormaps["viridis"].resampled(10)
smap = mpl.colormaps["RdBu"].resampled(10)
# 读取Excel文件
df1 = pd.read_excel('/Users/duan/Desktop/数据/Single.xlsx', sheet_name='Sheet1')
df2 = pd.read_excel('/Users/duan/Desktop/数据/Multiple.xlsx', sheet_name='Sheet1')
df3 = pd.read_excel('/Users/duan/Desktop/数据/Outside.xlsx', sheet_name='Sheet1')

flux1 = df1['Flux']
CME1= df1['CME']
d1ch1 = df1['FisrtPeak13-16Mev/(cm^2 sr MeV s)']
d1ch2 = df1['FisrtPeak16 - 20MeV/(cm^2 sr MeV s)']
d1ch3 = df1['FisrtPeak20 - 25 MeV/(cm^2 sr MeV s)']
d1ch4 = df1['FisrtPeak25 - 32 MeV/(cm^2 sr MeV s)']
d1ch5 = df1['FisrtPeak32 - 40 MeV/(cm^2 sr MeV s)']
d1ch6 = df1['FisrtPeak40 - 50 MeV/(cm^2 sr MeV s)']
d1ch7 = df1['FisrtPeak50 - 64 MeV/(cm^2 sr MeV s)']
d1ch8 = df1['FisrtPeak64 - 80 MeV/(cm^2 sr MeV s)']
d1ch9 = df1['FisrtPeak80 - 100 MeV/(cm^2 sr MeV s)']
d1ch10 = df1['FisrtPeak100 - 130 MeV/(cm^2 sr MeV s)']
flux2 = df2['Flux']
CME2= df2['CME']
d2ch1 = df2['FisrtPeak13-16Mev/(cm^2 sr MeV s)']
d2ch2 = df2['FisrtPeak16 - 20MeV/(cm^2 sr MeV s)']
d2ch3 = df2['FisrtPeak20 - 25 MeV/(cm^2 sr MeV s)']
d2ch4 = df2['FisrtPeak25 - 32 MeV/(cm^2 sr MeV s)']
d2ch5 = df2['FisrtPeak32 - 40 MeV/(cm^2 sr MeV s)']
d2ch6 = df2['FisrtPeak40 - 50 MeV/(cm^2 sr MeV s)']
d2ch7 = df2['FisrtPeak50 - 64 MeV/(cm^2 sr MeV s)']
d2ch8 = df2['FisrtPeak64 - 80 MeV/(cm^2 sr MeV s)']
d2ch9 = df2['FisrtPeak80 - 100 MeV/(cm^2 sr MeV s)']
d2ch10 = df2['FisrtPeak100 - 130 MeV/(cm^2 sr MeV s)']
flux3 = df3['Flux']
CME3= df3['CME']
d3ch1 = df3['FisrtPeak13-16Mev/(cm^2 sr MeV s)']
d3ch2 = df3['FisrtPeak16 - 20MeV/(cm^2 sr MeV s)']
d3ch3 = df3['FisrtPeak20 - 25 MeV/(cm^2 sr MeV s)']
d3ch4 = df3['FisrtPeak25 - 32 MeV/(cm^2 sr MeV s)']
d3ch5 = df3['FisrtPeak32 - 40 MeV/(cm^2 sr MeV s)']
d3ch6 = df3['FisrtPeak40 - 50 MeV/(cm^2 sr MeV s)']
d3ch7 = df3['FisrtPeak50 - 64 MeV/(cm^2 sr MeV s)']
d3ch8 = df3['FisrtPeak64 - 80 MeV/(cm^2 sr MeV s)']
d3ch9 = df3['FisrtPeak80 - 100 MeV/(cm^2 sr MeV s)']
d3ch10 = df3['FisrtPeak100 - 130 MeV/(cm^2 sr MeV s)']

# 假设你要绘制的两列数据的列名分别是'Column1'和'Column2'
flux_data_array = pd.concat([flux1, flux2, flux3])
CME_array = pd.concat([CME1, CME2, CME3])
ch1_data_array = pd.concat([d1ch1, d2ch1, d3ch1])
ch2_data_array = pd.concat([d1ch2, d2ch2, d3ch2])
ch3_data_array = pd.concat([d1ch3, d2ch3, d3ch3])
ch4_data_array = pd.concat([d1ch4, d2ch4, d3ch4])
ch5_data_array = pd.concat([d1ch5, d2ch5, d3ch5])
ch6_data_array = pd.concat([d1ch6, d2ch6, d3ch6])
ch7_data_array = pd.concat([d1ch7, d2ch7, d3ch7])
ch8_data_array = pd.concat([d1ch8, d2ch8, d3ch8])
ch9_data_array = pd.concat([d1ch9, d2ch9, d3ch9])
ch10_data_array = pd.concat([d1ch10, d2ch10, d3ch10])
# 绘制散点图
fig = plt.figure(figsize=(20, 10))
ax1 = fig.add_subplot(2, 5, 1)
ax2 = fig.add_subplot(2, 5, 2)
ax3 = fig.add_subplot(2, 5, 3)
ax4 = fig.add_subplot(2, 5, 4)
ax5 = fig.add_subplot(2, 5, 5)
ax6 = fig.add_subplot(2, 5, 6)
ax7 = fig.add_subplot(2, 5, 7)
ax8 = fig.add_subplot(2, 5, 8)
ax9 = fig.add_subplot(2, 5, 9)
ax10 = fig.add_subplot(2, 5, 10)
# 设置图表标题和坐标轴标签

mask1 =  ~np.isnan(d1ch1)
mask2 =  ~np.isnan(d1ch2)
mask3 =  ~np.isnan(d1ch3)
mask4 =  ~np.isnan(d1ch4)
mask5 =  ~np.isnan(d1ch5)
mask6 =  ~np.isnan(d1ch6)
mask7 =  ~np.isnan(d1ch7)
mask8 =  ~np.isnan(d1ch8)
mask9 =  ~np.isnan(d1ch9)
mask10 =  ~np.isnan(d1ch10)

ax1.scatter(CME1[mask1], d1ch1[mask1],facecolor='none',ec=smap(0.1),s=100,linewidths=1.5)
#all_CME = pd.concat([CME_s, CME_m, CME_o])
#corr, p = pearsonr(all_p, all_CME)
#ax1.text(0.05,0.9, 'r = %.2f' % corr, transform=ax1.transAxes,fontweight='bold')
#ax1.text(0.05,0.8, 'p = %.2f' % p, transform=ax1.transAxes,fontweight='bold')
ax2.scatter(CME1[mask2], d1ch2[mask2],facecolor='none',ec=smap(0.1),s=100,linewidths=1.5)
ax3.scatter(CME1[mask3], d1ch3[mask3],facecolor='none',ec=smap(0.1),s=100,linewidths=1.5)
ax4.scatter(CME1[mask4], d1ch4[mask4],facecolor='none',ec=smap(0.1),s=100,linewidths=1.5)
ax5.scatter(CME1[mask5], d1ch5[mask5],facecolor='none',ec=smap(0.1),s=100,linewidths=1.5)
ax6.scatter(CME1[mask6], d1ch6[mask6],facecolor='none',ec=smap(0.1),s=100,linewidths=1.5)
ax7.scatter(CME1[mask7], d1ch7[mask7],facecolor='none',ec=smap(0.1),s=100,linewidths=1.5)
ax8.scatter(CME1[mask8], d1ch8[mask8],facecolor='none',ec=smap(0.1),s=100,linewidths=1.5)
ax9.scatter(CME1[mask9], d1ch9[mask9],facecolor='none',ec=smap(0.1),s=100,linewidths=1.5)
ax10.scatter(CME1[mask10], d1ch10[mask10],facecolor='none',ec=smap(0.1),s=100,linewidths=1.5)





ax1.set_title('Peak Protons Flux of 13-16Mev')
ax1.set_xscale('log')
ax1.set_yscale('log')
ax1.set_xticks([10**(2.8),10**(3.0),10**(3.2),10**(3.4)])
ax1.set_xticklabels(['$10^{2.8}$','$10^{3.0}$','$10^{3.2}$','$10^{3.4}$'])
ax1.set_xlabel('CME speed [km/s]')
ax1.set_yticks([10 ** (-4), 10 ** (-2.5), 10 ** (-1), 10 ** (0.5), 10 ** (1.5)])
ax1.set_yticklabels(['-4', '-2.5', '-1', '0.5', '1.5'])
ax1.set_ylabel('Flux(log)/(cm^2 sr MeV s)')
ax1.legend(fontsize=9)

ax2.set_title('Peak Protons Flux of 16-20Mev')
ax2.set_xscale('log')
ax2.set_yscale('log')

ax2.set_yticks([10 ** (-4), 10 ** (-2.5), 10 ** (-1), 10 ** (0.5), 10 ** (1.5)])

ax2.set_yticklabels(['-4', '-2.5', '-1', '0.5', '1.5'])

ax2.set_xticks([10**(2.8),10**(3.0),10**(3.2),10**(3.4)])
ax2.set_xticklabels(['$10^{2.8}$','$10^{3.0}$','$10^{3.2}$','$10^{3.4}$'])
ax2.set_xlabel('CME speed [km/s]')
ax2.set_ylabel('Flux(log)/(cm^2 sr MeV s)')


ax3.set_title('Peak Protons Flux of 13-16Mev')
ax3.set_xscale('log')
ax3.set_yscale('log')
ax3.set_xticks([10**(2.8),10**(3.0),10**(3.2),10**(3.4)])
ax3.set_xticklabels(['$10^{2.8}$','$10^{3.0}$','$10^{3.2}$','$10^{3.4}$'])
ax3.set_xlabel('CME speed [km/s]')
ax3.set_yticks([10 ** (-4), 10 ** (-2.5), 10 ** (-1), 10 ** (0.5), 10 ** (1.5)])
ax3.set_yticklabels(['-4', '-2.5', '-1', '0.5', '1.5'])
ax3.set_ylabel('Flux(log)/(cm^2 sr MeV s)')
ax3.legend(fontsize=9)


ax4.set_title('Peak Protons Flux of 13-16Mev')
ax4.set_xscale('log')
ax4.set_yscale('log')
ax4.set_xticks([10**(2.8),10**(3.0),10**(3.2),10**(3.4)])
ax4.set_xticklabels(['$10^{2.8}$','$10^{3.0}$','$10^{3.2}$','$10^{3.4}$'])
ax4.set_xlabel('CME speed [km/s]')
ax4.set_yticks([10 ** (-4), 10 ** (-2.5), 10 ** (-1), 10 ** (0.5), 10 ** (1.5)])
ax4.set_yticklabels(['-4', '-2.5', '-1', '0.5', '1.5'])
ax4.set_ylabel('Flux(log)/(cm^2 sr MeV s)')
ax4.legend(fontsize=9)


ax5.set_title('Peak Protons Flux of 13-16Mev')
ax5.set_xscale('log')
ax5.set_yscale('log')
ax5.set_xticks([10**(2.8),10**(3.0),10**(3.2),10**(3.4)])
ax5.set_xticklabels(['$10^{2.8}$','$10^{3.0}$','$10^{3.2}$','$10^{3.4}$'])
ax5.set_xlabel('CME speed [km/s]')
ax5.set_yticks([10 ** (-4), 10 ** (-2.5), 10 ** (-1), 10 ** (0.5), 10 ** (1.5)])
ax5.set_yticklabels(['-4', '-2.5', '-1', '0.5', '1.5'])
ax5.set_ylabel('Flux(log)/(cm^2 sr MeV s)')
ax5.legend(fontsize=9)


ax6.set_title('Peak Protons Flux of 13-16Mev')
ax6.set_xscale('log')
ax6.set_yscale('log')
ax6.set_xticks([10**(2.8),10**(3.0),10**(3.2),10**(3.4)])
ax6.set_xticklabels(['$10^{2.8}$','$10^{3.0}$','$10^{3.2}$','$10^{3.4}$'])
ax6.set_xlabel('CME speed [km/s]')
ax6.set_yticks([10 ** (-4), 10 ** (-2.5), 10 ** (-1), 10 ** (0.5), 10 ** (1.5)])
ax6.set_yticklabels(['-4', '-2.5', '-1', '0.5', '1.5'])
ax6.set_ylabel('Flux(log)/(cm^2 sr MeV s)')
ax6.legend(fontsize=9)

ax7.set_title('Peak Protons Flux of 13-16Mev')
ax7.set_xscale('log')
ax7.set_yscale('log')
ax7.set_xticks([10**(2.8),10**(3.0),10**(3.2),10**(3.4)])
ax7.set_xticklabels(['$10^{2.8}$','$10^{3.0}$','$10^{3.2}$','$10^{3.4}$'])
ax7.set_xlabel('CME speed [km/s]')
ax7.set_yticks([10 ** (-4), 10 ** (-2.5), 10 ** (-1), 10 ** (0.5), 10 ** (1.5)])
ax7.set_yticklabels(['-4', '-2.5', '-1', '0.5', '1.5'])
ax7.set_ylabel('Flux(log)/(cm^2 sr MeV s)')
ax7.legend(fontsize=9)


ax8.set_title('Peak Protons Flux of 13-16Mev')
ax8.set_xscale('log')
ax8.set_yscale('log')
ax8.set_xticks([10**(2.8),10**(3.0),10**(3.2),10**(3.4)])
ax8.set_xticklabels(['$10^{2.8}$','$10^{3.0}$','$10^{3.2}$','$10^{3.4}$'])
ax8.set_xlabel('CME speed [km/s]')
ax8.set_yticks([10 ** (-4), 10 ** (-2.5), 10 ** (-1), 10 ** (0.5), 10 ** (1.5)])
ax8.set_yticklabels(['-4', '-2.5', '-1', '0.5', '1.5'])
ax8.set_ylabel('Flux(log)/(cm^2 sr MeV s)')
ax8.legend(fontsize=9)


ax9.set_title('Peak Protons Flux of 13-16Mev')
ax9.set_xscale('log')
ax9.set_yscale('log')
ax9.set_xticks([10**(2.8),10**(3.0),10**(3.2),10**(3.4)])
ax9.set_xticklabels(['$10^{2.8}$','$10^{3.0}$','$10^{3.2}$','$10^{3.4}$'])
ax9.set_xlabel('CME speed [km/s]')
ax9.set_yticks([10 ** (-4), 10 ** (-2.5), 10 ** (-1), 10 ** (0.5), 10 ** (1.5)])
ax9.set_yticklabels(['-4', '-2.5', '-1', '0.5', '1.5'])
ax9.set_ylabel('Flux(log)/(cm^2 sr MeV s)')
ax9.legend(fontsize=9)


ax10.set_title('Peak Protons Flux of 13-16Mev')
ax10.set_xscale('log')
ax10.set_yscale('log')
ax10.set_xticks([10**(2.8),10**(3.0),10**(3.2),10**(3.4)])
ax10.set_xticklabels(['$10^{2.8}$','$10^{3.0}$','$10^{3.2}$','$10^{3.4}$'])
ax10.set_xlabel('CME speed [km/s]')
ax10.set_yticks([10 ** (-4), 10 ** (-2.5), 10 ** (-1), 10 ** (0.5), 10 ** (1.5)])
ax10.set_yticklabels(['-4', '-2.5', '-1', '0.5', '1.5'])
ax10.set_ylabel('Flux(log)/(cm^2 sr MeV s)')
ax10.legend(fontsize=9)

plt.tight_layout()
# 显示图表
plt.show()
