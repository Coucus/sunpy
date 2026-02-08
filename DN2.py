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
gmap = mpl.cm.get_cmap("Greens", 10)
arcsecs = u.def_unit('arcsecs', u.arcsec)
# 启用自定义单位
u.add_enabled_units([arcsecs])
Iris1330 = spio.readsav('/Users/duan/Desktop/数据/liting_figure/fig2/maps_1330.sav')
data1 = spio.readsav('/Users/duan/Desktop/数据/liting_figure/fig2/inten_n1.sav')
data2 = spio.readsav('/Users/duan/Desktop/数据/liting_figure/fig2/inten_n2.sav')
data3 = spio.readsav('/Users/duan/Desktop/数据/liting_figure/fig2/inten_n3.sav')
fig = plt.figure(figsize=(20, 16),dpi=200)
ax1 = fig.add_axes([0.07, 0.65, 0.25, 0.3])
ax2 = fig.add_axes([0.07, 0.4, 0.25, 0.3])
ax3 = fig.add_axes([0.07, 0.15, 0.25, 0.3])
ax4 = fig.add_axes([0.34, 0.65, 0.25, 0.3])
ax5 = fig.add_axes([0.34, 0.4, 0.25, 0.3])
ax6 = fig.add_axes([0.34, 0.15, 0.25, 0.3])
ax7 = fig.add_axes([0.65, 0.71, 0.32, 0.18])
ax1.imshow(np.log10(Iris1330['map_1330'][1]),vmin=0,vmax=2.5,cmap='euvi195')
ax2.imshow(np.log10(Iris1330['map_1330'][2]),vmin=0,vmax=2.5,cmap='euvi195')
ax3.imshow(np.log10(Iris1330['map_1330'][3]),vmin=0,vmax=2.5,cmap='euvi195')
ax4.imshow(np.log10(Iris1330['map_1330'][4]),vmin=0,vmax=2.5,cmap='euvi195')
ax5.imshow(np.log10(Iris1330['map_1330'][5]),vmin=0,vmax=2.5,cmap='euvi195')
ax6.imshow(np.log10(Iris1330['map_1330'][6]),vmin=0,vmax=2.5,cmap='euvi195')

rect1 = patches.Rectangle((17.67, 6.67), 4.67, 7, linewidth=3, edgecolor=smap(1), facecolor='none')
#rect2 = patches.Rectangle((28, 10), 4, 6, linewidth=3, edgecolor=amap(5), facecolor='none')
rect3 = patches.Rectangle((27.67, 9.67), 4.67, 7, linewidth=3, edgecolor=gmap(3), facecolor='none')
# 将矩形添加到轴中
ax1.add_patch(rect1)
ax1.add_patch(rect3)
rect1 = patches.Rectangle((17.67, 6.67), 4.67, 7, linewidth=3, edgecolor=smap(1), facecolor='none',linestyle='--',alpha=0.8)
#rect2 = patches.Rectangle((28, 10), 4, 6, linewidth=3, edgecolor=amap(5), facecolor='none')
rect3 = patches.Rectangle((27.67, 9.67), 4.67, 7, linewidth=3, edgecolor=gmap(3), facecolor='none',linestyle='--',alpha=0.8)
ax2.add_patch(rect1)
ax2.add_patch(rect3)
rect1 = patches.Rectangle((17.67, 6.67), 4.67, 7, linewidth=3, edgecolor=smap(1), facecolor='none')
#rect2 = patches.Rectangle((28, 10), 4, 6, linewidth=3, edgecolor=amap(5), facecolor='none')
rect3 = patches.Rectangle((27.67, 9.67), 4.67, 7, linewidth=3, edgecolor=gmap(3), facecolor='none')
ax3.add_patch(rect1)
ax3.add_patch(rect3)
rect1 = patches.Rectangle((17.67, 6.67), 4.67, 7, linewidth=3, edgecolor=smap(1), facecolor='none',linestyle='--',alpha=0.8)
#rect2 = patches.Rectangle((28, 10), 4, 6, linewidth=3, edgecolor=amap(5), facecolor='none')
rect3 = patches.Rectangle((27.67, 9.67), 4.67, 7, linewidth=3, edgecolor=gmap(3), facecolor='none',linestyle='--',alpha=0.8)
ax4.add_patch(rect1)
ax4.add_patch(rect3)
rect1 = patches.Rectangle((17.67, 6.67), 4.67, 7, linewidth=3, edgecolor=smap(1), facecolor='none')
#rect2 = patches.Rectangle((28, 10), 4, 6, linewidth=3, edgecolor=amap(5), facecolor='none')
rect3 = patches.Rectangle((27.67, 9.67), 4.67, 7, linewidth=3, edgecolor=gmap(3), facecolor='none')
ax5.add_patch(rect1)
ax5.add_patch(rect3)
rect1 = patches.Rectangle((17.67, 6.67), 4.67, 7, linewidth=3, edgecolor=smap(1), facecolor='none',linestyle='--',alpha=0.8)
#rect2 = patches.Rectangle((28, 10), 4, 6, linewidth=3, edgecolor=amap(5), facecolor='none')
rect3 = patches.Rectangle((27.67, 9.67), 4.67, 7, linewidth=3, edgecolor=gmap(3), facecolor='none',linestyle='--',alpha=0.8)
ax6.add_patch(rect1)
ax6.add_patch(rect3)
ax7.plot(data1['sum'][25:80]/np.max(data1['sum'][25:80]),color=smap(1),linewidth=2,marker='o',markersize=10,alpha=0.7,label='K1')
ax7.plot(data3['sum'][25:80]/np.max(data3['sum'][25:80]),color=gmap(3),linewidth=2,marker='^',markersize=10,alpha=1,label='K2')
ax7.set_ylabel('Normalized Intensity',fontsize=20)
ax7.legend(fontsize=18)
ax1.invert_yaxis()
ax2.invert_yaxis()
ax3.invert_yaxis()
ax4.invert_yaxis()
ax5.invert_yaxis()
ax6.invert_yaxis()
ax1.set_ylabel('Solar Y',fontsize=25)
ax2.set_ylabel('Solar Y',fontsize=25)
ax3.set_ylabel('Solar Y',fontsize=25)
ax3.set_xlabel('Solar X',fontsize=25)
ax6.set_xlabel('Solar X',fontsize=25)
ax1.set_xticks([0,15,30,45])
ax1.set_xticklabels(['285"','290"','295"','300"'],fontsize=20)
ax1.set_yticks([5,20])
ax1.set_yticklabels(['-170"','-165"'],fontsize=20)
ax2.set_xticks([0,15,30,45])
ax2.set_xticklabels(['285"','290"','295"','300"'],fontsize=20)
ax2.set_yticks([5,20])
ax2.set_yticklabels(['-170"','-165"'],fontsize=20)
ax3.set_xticks([0,15,30,45])
ax3.set_xticklabels(['285"','290"','295"','300"'],fontsize=20)
ax3.set_yticks([5,20])
ax3.set_yticklabels(['-170"','-165"'],fontsize=20)
ax4.set_xticks([0,15,30,45])
ax4.set_xticklabels(['285"','290"','295"','300"'],fontsize=20)
ax4.set_yticks([5,20])
ax4.set_yticklabels([' ',' '],fontsize=20)
ax5.set_xticks([0,15,30,45])
ax5.set_xticklabels(['285"','290"','295"','300"'],fontsize=20)
ax5.set_yticks([5,20])
ax5.set_yticklabels([' ',' '],fontsize=20)
ax6.set_xticks([0,15,30,45])
ax6.set_xticklabels(['285"','290"','295"','300"'],fontsize=20)
ax6.set_yticks([5,20])
ax6.set_yticklabels([' ',' '],fontsize=20)
ax7.set_xticks([0,34])
ax7.set_xticklabels(['09:47:22','09:47:52'],fontsize=20)
ax7.tick_params(axis='y', labelsize=20)
ax7.grid(True,alpha=0.5)
ax7.set_xlabel('Time (UT)',fontsize=20)
ax1.text(0.05 ,0.9, r'$09:47:30.502$ UT',transform=ax1.transAxes,color='white',fontsize=15)
ax1.text(0.33 ,0.5, r'$K1$',transform=ax1.transAxes,color=smap(1),fontsize=20)
ax1.text(0.5 ,0.6, r'$K2$',transform=ax1.transAxes,color=gmap(3),fontsize=20)

ax2.text(0.05 ,0.9, r'$09:47:33.112$ UT',transform=ax2.transAxes,color='white',fontsize=15)
ax3.text(0.05 ,0.9, r'$09:47:37.402$ UT',transform=ax3.transAxes,color='white',fontsize=15)
ax4.text(0.05 ,0.9, r'$09:47:39.090$ UT',transform=ax4.transAxes,color='white',fontsize=15)
ax5.text(0.05 ,0.9, r'$09:47:42.533$ UT',transform=ax5.transAxes,color='white',fontsize=15)
ax6.text(0.05 ,0.9, r'$09:47:45.121$ UT',transform=ax6.transAxes,color='white',fontsize=15)

#------------------------------------------------------------------------------------------------------------------
ax8=fig.add_axes([0.65, 0.45, 0.16, 0.2])
ax9=fig.add_axes([0.81, 0.45, 0.16, 0.2])
colors = ["white", "lightblue", "blue", "darkblue"]
cmap_white_blue = LinearSegmentedColormap.from_list("my_white_blue", colors)


colors = [(1, 1, 1), (0, 0, 1)]  # 白色到蓝色
cmap_name = "white_to_blue"
white_to_blue_cmap = LinearSegmentedColormap.from_list(cmap_name, colors)

#nx = data1['px1']-data1['px0']
#ny = data1['py1']-data1['py0']

start=25
end=80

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


ax8.plot(time1,21+lc1_de/10,color=smap(1),linewidth=3,label='K1 Detrended',alpha=0.7)
ax8.plot(time1,21+0*lc1_de,color='black',linewidth=3,linestyle='--')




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
ax8.set_xticks([0,34])
ax8.set_xticklabels(['09:47:22','09:47:52'],fontsize=20)
ax8.set_ylim([np.min(period),np.max(period)])
ax8.legend()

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
ax9.legend(loc='upper right',fontsize=10)
ax9.grid(True,alpha=0.5)

ax9.set_xlabel('Normalized Power',fontsize=20)
#---------------------------------------------------------------------
ax10=fig.add_axes([0.65, 0.2, 0.16, 0.2])
ax11=fig.add_axes([0.81, 0.2, 0.16, 0.2])
start=25
end=80

lc_1 = data3['sum']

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


ax10.plot(time1,21+lc1_de/15,color=gmap(3),linewidth=3,label='K2 Detrended')
ax10.plot(time1,21+0*lc1_de,color='black',linewidth=3,linestyle='--')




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
ax10.set_xticks([0,34])
ax10.set_xticklabels(['09:47:22','09:47:52'],fontsize=20)
ax10.set_ylim([np.min(period),np.max(period)])
ax10.legend()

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
ax11.legend(loc='upper right',fontsize=10)
ax11.grid(True,alpha=0.5)
ax11.set_xlabel('Normalized Power',fontsize=20)

ax1.text(0.0 ,1.04, r'$A1$',transform=ax1.transAxes,color='black',fontsize=30)
ax2.text(0.0 ,1.04, r'$A2$',transform=ax2.transAxes,color='black',fontsize=30)
ax3.text(0.0 ,1.04, r'$A3$',transform=ax3.transAxes,color='black',fontsize=30)
ax4.text(0.0 ,1.04, r'$A4$',transform=ax4.transAxes,color='black',fontsize=30)
ax5.text(0.0 ,1.04, r'$A5$',transform=ax5.transAxes,color='black',fontsize=30)
ax6.text(0.0 ,1.04, r'$A6$',transform=ax6.transAxes,color='black',fontsize=30)
ax7.text(0.0 ,1.04, r'$B$',transform=ax7.transAxes,color='black',fontsize=30)
ax8.text(0.0 ,1.04, r'$C$',transform=ax8.transAxes,color='black',fontsize=30)
ax10.text(0.0 ,1.04, r'$D$',transform=ax10.transAxes,color='black',fontsize=30)

ax1.tick_params(axis='both', which='major', length=5,width=2)
ax2.tick_params(axis='both', which='major', length=5,width=2)
ax3.tick_params(axis='both', which='major', length=5,width=2)
ax4.tick_params(axis='both', which='major', length=5,width=2)
ax5.tick_params(axis='both', which='major', length=5,width=2)
ax6.tick_params(axis='both', which='major', length=5,width=2)
ax7.tick_params(axis='both', which='major', length=5,width=2)
ax8.tick_params(axis='both', which='major', length=5,width=2)
ax9.tick_params(axis='both', which='major', length=5,width=2)
ax10.tick_params(axis='both', which='major', length=5,width=2)

#ax2.arrow(23, 5, 8, 2, head_width=1, head_length=1, fc='white', ec='white',width=0.4,alpha=0.8,)
plt.show()


