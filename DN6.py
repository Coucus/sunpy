import matplotlib.colors
import matplotlib.pyplot as plt
from matplotlib.patches import ConnectionPatch
import astropy.units as u
from astropy.coordinates import SkyCoord
import sunpy.map
import matplotlib.patches as patches
import numpy as np
from sunpy.map import Map
import matplotlib as mpl
from scipy import signal
from waveletFunctions import wavelet, wave_signif
from matplotlib.colors import LinearSegmentedColormap
import scipy.io as spio
cmap = mpl.cm.get_cmap("viridis", 10)
smap = mpl.cm.get_cmap("spring", 10)
amap = mpl.cm.get_cmap("cool", 15)
tmap = mpl.cm.get_cmap("winter", 10)
pmap = mpl.cm.get_cmap("Purples", 10)
gmap = mpl.cm.get_cmap("Greens", 10)
ppmap = mpl.cm.get_cmap("RdPu", 10)
arcsecs = u.def_unit('arcsecs', u.arcsec)
# 启用自定义单位
u.add_enabled_units([arcsecs])
Iris1330 = spio.readsav('/Users/duan/Desktop/数据/liting_figure/sfig3/maps_1330.sav')
data1 = spio.readsav('/Users/duan/Desktop/数据/liting_figure/sfig3/inten_n4.sav')
data2 = spio.readsav('/Users/duan/Desktop/数据/liting_figure/sfig3/inten_n5.sav')
fig = plt.figure(figsize=(21, 17),dpi=200)
ax1 = fig.add_axes([0.1, 0.69, 0.35, 0.29])
ax2 = fig.add_axes([0.1, 0.38, 0.35, 0.29])
ax3 = fig.add_axes([0.1, 0.07, 0.35, 0.29])
ax4 = fig.add_axes([0.53, 0.71, 0.4, 0.25])
ax1.imshow(np.log10(Iris1330['map_1330'][9]),vmin=0,vmax=2.5,cmap='euvi195')
ax2.imshow(np.log10(Iris1330['map_1330'][10]),vmin=0,vmax=2.5,cmap='euvi195')
ax3.imshow(np.log10(Iris1330['map_1330'][11]),vmin=0,vmax=2.5,cmap='euvi195')
ax4.plot(data1['sum'][25:120]/np.max(data1['sum'][25:120]),color=amap(2),linewidth=3,alpha=0.8,marker='o',markersize=10,label='K9')
ax4.plot(data2['sum'][25:120]/np.max(data2['sum'][25:120]),color=tmap(8),linewidth=3,alpha=0.6,marker='^',markersize=10,label='K10')
ax4.set_xticks([0,34,68])
ax4.legend(fontsize=18)
ax4.set_xticklabels(['09:47:20','09:47:50','09:48:20'],fontsize=20)
ax4.set_xlabel('Time (UT since 2024/08/25 09:44:08)',fontsize=25)
ax4.set_ylabel('Intensity',fontsize=25)
ax4.tick_params(axis='both', labelsize=20)
ax1.invert_yaxis()
ax2.invert_yaxis()
ax3.invert_yaxis()
ax1.set_xticks([0,15,30,45])
ax1.set_xticklabels(['285"','290"','295"','300"'],fontsize=20)
ax1.set_yticks([5,20])
ax1.set_yticklabels(['-170"','-165"'],fontsize=20)
ax1.set_ylabel('Solar Y',fontsize=25)
ax1.text(0.05 ,0.36, r'$K9$',transform=ax1.transAxes,color=amap(2),fontsize=30)
ax1.text(0.6 ,0.6, r'$K10$',transform=ax1.transAxes,color=tmap(8),fontsize=30)

ax2.set_xticks([0,15,30,45])
ax2.set_xticklabels(['285"','290"','295"','300"'],fontsize=20)
ax2.set_yticks([5,20])
ax2.set_yticklabels(['-170"','-165"'],fontsize=20)
ax2.set_ylabel('Solar Y',fontsize=25)

ax3.set_xticks([0,15,30,45])
ax3.set_xticklabels(['285"','290"','295"','300"'],fontsize=20)
ax3.set_yticks([5,20])
ax3.set_yticklabels(['-170"','-165"'],fontsize=20)
ax3.set_ylabel('Solar Y',fontsize=25)
ax3.set_xlabel('Solar X',fontsize=25)

ax1.text(0.0 ,1.04, r'$A$',transform=ax1.transAxes,color='black',fontsize=35)
ax2.text(0.0 ,1.04, r'$B$',transform=ax2.transAxes,color='black',fontsize=35)
ax3.text(0.0 ,1.04, r'$C$',transform=ax3.transAxes,color='black',fontsize=35)
ax4.text(0.0 ,1.04, r'$D$',transform=ax4.transAxes,color='black',fontsize=35)


rect1 = patches.Rectangle((3,4.67), 4.67, 4.67, linewidth=3, edgecolor=amap(2), facecolor='none')
#rect2 = patches.Rectangle((28, 10), 4, 6, linewidth=3, edgecolor=amap(5), facecolor='none')
rect3 = patches.Rectangle((32.67, 11.33), 4.67, 4.67, linewidth=3, edgecolor=tmap(9), facecolor='none')
ax1.add_patch(rect1)
ax1.add_patch(rect3)
rect1 = patches.Rectangle((3,4.67), 4.67, 4.67, linewidth=3, edgecolor=amap(2), facecolor='none',linestyle='--')
#rect2 = patches.Rectangle((28, 10), 4, 6, linewidth=3, edgecolor=amap(5), facecolor='none')
rect3 = patches.Rectangle((32.67, 11.33), 4.67, 4.67, linewidth=3, edgecolor=tmap(9), facecolor='none',linestyle='--')
ax2.add_patch(rect1)
ax2.add_patch(rect3)
rect1 = patches.Rectangle((3,4.67), 4.67, 4.67, linewidth=3, edgecolor=amap(2), facecolor='none')
#rect2 = patches.Rectangle((28, 10), 4, 6, linewidth=3, edgecolor=amap(5), facecolor='none')
rect3 = patches.Rectangle((32.67, 11.33), 4.67, 4.67, linewidth=3, edgecolor=tmap(9), facecolor='none')
ax3.add_patch(rect1)
ax3.add_patch(rect3)
ax4.grid(True,alpha=0.5)
colors = ["white", "lightblue", "blue", "darkblue"]
cmap_white_blue = LinearSegmentedColormap.from_list("my_white_blue", colors)

ax8 =  fig.add_axes([0.53, 0.4, 0.2, 0.24])
ax9 = fig.add_axes([0.73, 0.4, 0.2, 0.24])
colors = [(1, 1, 1), (0, 0, 1)]  # 白色到蓝色
cmap_name = "white_to_blue"
white_to_blue_cmap = LinearSegmentedColormap.from_list(cmap_name, colors)

#nx = data1['px1']-data1['px0']
#ny = data1['py1']-data1['py0']

start=25
end=120

lc_1 = data1['sum']

lc1_de = lc_1[start:end] - signal.savgol_filter(lc_1[start:end],15,3)
nrange = len(lc_1)

variance = np.std(lc1_de)**2

#begin wavelet analysis
dt = 0.87 #sec
pad = 1 #pad the time series with zeroes
dj=-1


s0=-1
j1=-1
mother = 'MORLET'


wave, period, scale, coi = wavelet(lc1_de,dt,pad,dj,s0,j1,mother)

power = (np.abs(wave))**2
global_ws = (np.sum(power,axis=1)/(end-start))

#significance levels:
signif = wave_signif(([variance]),dt=dt,sigtest=0,scale=scale,
                     mother=mother)
sig95 = signif[:,np.newaxis].dot(np.ones(end-start)[np.newaxis,:])
sig95 = power/sig95

#global wavelet spectrum & significance levels:
dof = (end-start) - scale
global_signif = wave_signif(variance,dt=dt,scale=scale,sigtest=1,
                            dof=dof,mother=mother)

time1 = np.arange(end-start)


ax8.plot(time1,25+lc1_de/15,color=amap(2),linewidth=3,label='K9 Detrended')
ax8.plot(time1,25+0*lc1_de,color='black',linewidth=3,linestyle='--')




#levels = [1e-3,1e-1,5e-1,1e1,5e1,100]

mask = power < sig95
power_masked = np.where(mask, 0, power)

CS = ax8.contourf(time1,period,power_masked)
im = ax8.contourf(CS,cmap='Blues')
ax8.set_xlabel('Time (UT)',fontsize=20)
ax8.set_ylabel('Period (sec)',fontsize=20)
#plt.title('Wavelet Spectrum')
#plt3.text(9.0,200,str('(b)'),font='Dutch801 Rm BT',fontsize=12,color='k')



#95 significance level
ax8.contour(time1,period,sig95,[-99,1],colors='black',alpha=0.5,linestyles='--',)
ax8.contourf(time1,period,sig95,[-99,1],colors='w',alpha=1,)
ax8.plot(time1,coi[0:-1],'black',linewidth=2,linestyle='-',alpha=0.6)
#ax3.plot(time1,coi,'black',linewidth=2,linestyle='-',alpha=0.6)
ax8.plot([],[],label='95% Significance',linestyle='--',alpha=0.5,color='black')
ax8.set_yscale('log')
ax8.invert_yaxis()
ax8.tick_params(axis='y', labelsize=20)
ax8.set_xticks([0,34,68])
ax8.set_xticklabels(['09:47:20','09:47:50','09:48:20'],fontsize=20)
ax8.set_ylim([np.min(period),np.max(period)])
ax8.legend(fontsize=12)

x_p = ['0.25','0.50','0.75','1.00']
x_scale = len(x_p)

#Plot global wavelet spectrum

ax9.plot(global_ws,period,color=amap(5),linewidth=2,label='Global Wavelet Spectrum')
ax9.plot(global_signif,period,'--',color='orange',linewidth=3,label='95% Significance')
#plt4.set_xticks(range(0,len(global_ws),int(len(global_ws)/2)),labels = x_p)
ax9.set_xticks(ticks=[0.25*np.max(global_ws),0.5*np.max(global_ws),0.75*np.max(global_ws),1.0*np.max(global_ws)],
                labels=x_p,fontsize=20)
ax9.set_ylim([np.min(period),np.max(period)])
ax9.set_yscale('log')
ax9.set_yticklabels([],fontsize=20)
ax9.axhline(period[np.argmax(global_ws)], color=amap(9), linestyle='--',linewidth=4)
ax9.text(0.03 ,0.4, r'period={:.2f}s'.format(period[np.argmax(global_ws)]),transform=ax9.transAxes,color=amap(9),fontsize=20)
ax9.legend(loc='upper right',fontsize=12)
ax9.grid(True,alpha=0.5)

ax9.set_xlabel('Normalized Power',fontsize=20)
#----------------------------------------------------------------------

ax10 =  fig.add_axes([0.53, 0.1, 0.2, 0.24])
ax11 =  fig.add_axes([0.73, 0.1, 0.2, 0.24])
lc_1 = data2['sum']

lc1_de = lc_1[start:end] - signal.savgol_filter(lc_1[start:end],15,3)
nrange = len(lc_1)

variance = np.std(lc1_de)**2

#begin wavelet analysis
dt = 0.87 #sec
pad = 1 #pad the time series with zeroes
dj=-1


s0=-1
j1=-1
mother = 'MORLET'


wave, period, scale, coi = wavelet(lc1_de,dt,pad,dj,s0,j1,mother)

power = (np.abs(wave))**2
global_ws = (np.sum(power,axis=1)/(end-start))

#significance levels:
signif = wave_signif(([variance]),dt=dt,sigtest=0,scale=scale,
                     mother=mother)
sig95 = signif[:,np.newaxis].dot(np.ones(end-start)[np.newaxis,:])
sig95 = power/sig95

#global wavelet spectrum & significance levels:
dof = (end-start) - scale
global_signif = wave_signif(variance,dt=dt,scale=scale,sigtest=1,
                            dof=dof,mother=mother)

time1 = np.arange(end-start)


ax10.plot(time1,25+lc1_de/2,color=tmap(8),linewidth=3,label='K10 Detrended')
ax10.plot(time1,25+0*lc1_de,color='black',linewidth=3,linestyle='--')




#levels = [1e-3,1e-1,5e-1,1e1,5e1,100]

mask = power < sig95
power_masked = np.where(mask, 0, power)

CS = ax10.contourf(time1,period,power_masked)
im = ax10.contourf(CS,cmap='Blues')
ax10.set_xlabel('Time (UT)',fontsize=20)
ax10.set_ylabel('Period (sec)',fontsize=20)
#plt.title('Wavelet Spectrum')
#plt3.text(9.0,200,str('(b)'),font='Dutch801 Rm BT',fontsize=12,color='k')



#95 significance level
ax10.contour(time1,period,sig95,[-99,1],colors='black',alpha=0.5,linestyles='--',)
ax10.contourf(time1,period,sig95,[-99,1],colors='w',alpha=1,)
ax10.plot(time1,coi[0:-1],'black',linewidth=2,linestyle='-',alpha=0.6)
#ax3.plot(time1,coi,'black',linewidth=2,linestyle='-',alpha=0.6)
ax10.plot([],[],label='95% Significance',linestyle='--',alpha=0.5,color='black')
ax10.set_yscale('log')
ax10.invert_yaxis()
ax10.tick_params(axis='y', labelsize=20)
ax10.set_xticks([0,34,68])
ax10.set_xticklabels(['09:47:20','09:47:50','09:48:20'],fontsize=20)
ax10.set_ylim([np.min(period),np.max(period)])
ax10.legend(fontsize=12)

x_p = ['0.25','0.50','0.75','1.00']
x_scale = len(x_p)

#Plot global wavelet spectrum

ax11.plot(global_ws,period,color=amap(5),linewidth=2,label='Global Wavelet Spectrum')
ax11.plot(global_signif,period,'--',color='orange',linewidth=3,label='95% Significance')
#plt4.set_xticks(range(0,len(global_ws),int(len(global_ws)/2)),labels = x_p)
ax11.set_xticks(ticks=[0.25*np.max(global_ws),0.5*np.max(global_ws),0.75*np.max(global_ws),1.0*np.max(global_ws)],
                labels=x_p,fontsize=20)
ax11.set_ylim([np.min(period),np.max(period)])
ax11.set_yscale('log')
ax11.set_yticklabels([],fontsize=20)
ax11.axhline(period[np.argmax(global_ws)], color=amap(9), linestyle='--',linewidth=4)
ax11.text(0.03 ,0.4, r'period={:.2f}s'.format(period[np.argmax(global_ws)]),transform=ax11.transAxes,color=amap(9),fontsize=20)
ax11.legend(loc='upper right',fontsize=12)
ax11.grid(True,alpha=0.5)
ax1.text(0.05 ,0.9, r'09:47:52.104 UT',transform=ax1.transAxes,color='white',fontsize=24)
ax11.set_xlabel('Normalized Power',fontsize=20)
ax3.text(0.05 ,0.9, r'09:47:58.995 UT',transform=ax3.transAxes,color='white',fontsize=24)
ax2.text(0.05 ,0.9, r'09:47:55.565 UT',transform=ax2.transAxes,color='white',fontsize=24)
ax8.text(0.0 ,1.04, r'$E$',transform=ax8.transAxes,color='black',fontsize=35)
ax10.text(0.0 ,1.04, r'$F$',transform=ax10.transAxes,color='black',fontsize=35)

ax1.tick_params(axis='both', which='major', length=5,width=2)
ax2.tick_params(axis='both', which='major', length=5,width=2)
ax3.tick_params(axis='both', which='major', length=5,width=2)
ax4.tick_params(axis='both', which='major', length=5,width=2)

ax8.tick_params(axis='both', which='major', length=5,width=2)
ax9.tick_params(axis='both', which='major', length=5,width=2)
ax10.tick_params(axis='both', which='major', length=5,width=2)
ax11.tick_params(axis='both', which='major', length=5,width=2)
#ax2.arrow(10, 4, 8, 2, head_width=1, head_length=1, fc='white', ec='white',width=0.4,alpha=0.8,)
plt.show()

