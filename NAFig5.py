import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
import matplotlib.patches as patches
import numpy as np
import matplotlib as mpl
import sunpy.visualization.colormaps as cm
from scipy import signal
from waveletFunctions import wavelet, wave_signif
from matplotlib.colors import LinearSegmentedColormap
import scipy.io as spio
cmap = mpl.cm.get_cmap("viridis", 10)
smap = mpl.cm.get_cmap("spring", 10)
amap = mpl.cm.get_cmap("cool", 15)
tmap = mpl.cm.get_cmap("winter", 10)


data1 = spio.readsav('/Volumes/Seagate Backup Plus Drive/IRIS_highcadenceribbon/20201023/inten_n1.sav')
'''map = spio.readsav('/Users/duan/Desktop/数据/liting/fig5/maps_1330.sav')
data2 = spio.readsav('/Users/duan/Desktop/数据/liting/fig5/inten_n2.sav')
data3 = spio.readsav('/Users/duan/Desktop/数据/liting/fig5/inten_n3.sav')'''

fig = plt.figure(figsize=(22, 12))

gs1 = GridSpec(2, 1)
ax1 = plt.subplot(gs1[0, 0])
ax1.text(0.0 ,1.04, r'$a$',transform=ax1.transAxes,color='black',fontsize=30)

ax2 = plt.subplot(gs1[1, 0])
ax2.text(0.0 ,1.04, r'$b$',transform=ax2.transAxes,color='black',fontsize=30)
gs2 = GridSpec(2, 2)
ax3 = plt.subplot(gs2[0, 0])
ax3.text(0.0 ,1.04, r'$c$',transform=ax3.transAxes,color='black',fontsize=30)
ax4 = plt.subplot(gs2[0, 1])
ax5 = plt.subplot(gs2[1, 0])
ax5.text(0.0 ,1.04, r'$d$',transform=ax5.transAxes,color='black',fontsize=30)
ax6 = plt.subplot(gs2[1, 1])

gs1.update(left=0.05, right=0.48,  wspace=0,hspace=0.3)
gs2.update(left=0.55, right=0.98,  wspace=0,hspace=0.3)
#ax1.imshow(np.log10(map['map_1330'][1]),vmin=0,vmax=2.5,cmap='euvi195')
rect1 = patches.Rectangle((17, 7), 4, 6, linewidth=3, edgecolor=cmap(7), facecolor='none')
#rect2 = patches.Rectangle((28, 10), 4, 6, linewidth=3, edgecolor=amap(5), facecolor='none')
rect3 = patches.Rectangle((33, 12), 4, 6, linewidth=3, edgecolor=cmap(1), facecolor='none')

# 将矩形添加到轴中
'''ax1.add_patch(rect1)
#ax1.add_patch(rect2)
ax1.add_patch(rect3)
ax2.plot(data1['sum'][25:80]/np.max(data1['sum'][25:80]),color=cmap(7),linewidth=3,marker='o',markersize=10,alpha=0.5)
#ax2.plot(data2['sum'][25:80]/np.max(data2['sum'][25:80]),color=amap(5),linewidth=3,marker='o',markersize=8,alpha=0.6)
ax2.plot(data3['sum'][25:80]/np.max(data3['sum'][25:80]),color=cmap(1),linewidth=3,marker='^',markersize=8,alpha=0.6)
ax2.grid(True, alpha=0.4)'''

ax1.invert_yaxis()
ax1.set_xticks([0,15,30,45])
ax1.set_xticklabels(['285','290','295','300'],fontsize=20)
ax1.set_xlabel('Solar X (arcsec)',fontsize=20)
ax1.set_ylabel('Solar Y (arcsec)',fontsize=20)
ax1.set_title('$SJI$ 1330 $\AA$ 09:47:30 UT',fontsize=20)
ax1.set_yticks([5,20])
ax1.set_yticklabels(['-170','-165'],fontsize=20)
ax2.set_xticks([0,34])
ax2.set_xticklabels(['09:47:22','09:47:52'],fontsize=20)
ax2.set_xlabel('Time (UT)',fontsize=20)
ax2.set_ylabel('Normalize Intensity',fontsize=20)
ax2.tick_params(axis='y', labelsize=20)
#---------------------------------------------------------------------------------------------------------------------
colors = ["white", "lightblue", "blue", "darkblue"]
cmap_white_blue = LinearSegmentedColormap.from_list("my_white_blue", colors)


colors = [(1, 1, 1), (0, 0, 1)]  # 白色到蓝色
cmap_name = "white_to_blue"
white_to_blue_cmap = LinearSegmentedColormap.from_list(cmap_name, colors)

#nx = data1['px1']-data1['px0']
#ny = data1['py1']-data1['py0']

start=50
end=220

lc_1 = data1['sum']

lc1_de = lc_1[start:end] - signal.savgol_filter(lc_1[start:end],15,3)
nrange = len(lc_1)

variance = np.std(lc1_de)**2

#begin wavelet analysis
dt = 1.68 #sec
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


ax3.plot(time1,21+lc1_de,color=cmap(7),linewidth=3,label='L1 Detrended')
ax3.plot(time1,21+0*lc1_de,color='black',linewidth=3,linestyle='--')




#levels = [1e-3,1e-1,5e-1,1e1,5e1,100]

mask = power < sig95
power_masked = np.where(mask, 0, power)

CS = ax3.contourf(time1,period,power_masked)
im = ax3.contourf(CS,cmap='Blues')
ax3.set_xlabel('Time (UT)',fontsize=20)
ax3.set_ylabel('Period (sec)',fontsize=20)
#plt.title('Wavelet Spectrum')
#plt3.text(9.0,200,str('(b)'),font='Dutch801 Rm BT',fontsize=12,color='k')



#95 significance level
ax3.contour(time1,period,sig95,[-99,1],colors='black',alpha=0.5,linestyles='--',)
ax3.contourf(time1,period,sig95,[-99,1],colors='w',alpha=1,)
#ax3.plot(time1,coi[0:-1],'black',linewidth=2,linestyle='-',alpha=0.6)
ax3.plot(time1,coi,'black',linewidth=2,linestyle='-',alpha=0.6)
ax3.plot([],[],label='95% Significance',linestyle='--',alpha=0.5,color='black')
ax3.set_yscale('log')
ax3.invert_yaxis()
ax3.tick_params(axis='y', labelsize=20)
ax3.set_xticks([0,34])
ax3.set_xticklabels(['09:47:22','09:47:52'],fontsize=20)
ax3.set_ylim([np.min(period),np.max(period)])
ax3.legend()

x_p = ['0.25','0.50','0.75','1.00']
x_scale = len(x_p)

#Plot global wavelet spectrum

ax4.plot(global_ws,period,color=amap(5),linewidth=2,label='Global Wavelet Spectrum')
ax4.plot(global_signif,period,'--',color='orange',linewidth=5,label='95% Significance')
#plt4.set_xticks(range(0,len(global_ws),int(len(global_ws)/2)),labels = x_p)
ax4.set_xticks(ticks=[0.25*np.max(global_ws),0.5*np.max(global_ws),0.75*np.max(global_ws),1.0*np.max(global_ws)],
                labels=x_p,fontsize=20)
ax4.set_ylim([np.min(period),np.max(period)])
ax4.set_yscale('log')
ax4.set_yticklabels([],fontsize=20)
ax4.axhline(period[np.argmax(global_ws)], color=amap(9), linestyle='--',linewidth=4)
ax4.text(0.03 ,0.4, r'period={:.2f}s'.format(period[np.argmax(global_ws)]),transform=ax4.transAxes,color=amap(9),fontsize=20)
ax4.legend(loc='upper right',fontsize=10)
ax4.grid(True,alpha=0.5)

ax4.set_xlabel('Normalize Power',fontsize=20)

#________________________________________________________________________________________________________
'''start=25
end=80

lc_2 = data3['sum']

lc2_de = lc_2[start:end] - signal.savgol_filter(lc_2[start:end],15,3)
nrange = len(lc_2)

variance = np.std(lc2_de)**2

#begin wavelet analysis
dt = 0.87 #sec
pad = 1 #pad the time series with zeroes
dj=-1


s0=-1
j1=-1
mother = 'MORLET'


wave1, period, scale, coi = wavelet(lc2_de,dt,pad,dj,s0,j1,mother)

power = (np.abs(wave1))**2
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


ax5.plot(time1,22+lc2_de/22,color=cmap(1),linewidth=3,label='L2 Detrended')
ax5.plot(time1,22+0*lc2_de,color='black',linewidth=3,linestyle='--')




#levels = [1e-3,1e-1,5e-1,1e1,5e1,100]

mask = power < sig95
power_masked = np.where(mask, 0, power)

CS = ax5.contourf(time1,period,power_masked)
im = ax5.contourf(CS,cmap='Blues')
ax5.set_xlabel('Time (UT)',fontsize=20)
ax5.set_ylabel('Period (sec)',fontsize=20)
#plt.title('Wavelet Spectrum')
#plt3.text(9.0,200,str('(b)'),font='Dutch801 Rm BT',fontsize=12,color='k')



#95 significance level
ax5.contour(time1,period,sig95,[-99,1],colors='black',alpha=0.5,linestyles='--',)
ax5.contourf(time1,period,sig95,[-99,1],colors='w',alpha=1,)
ax5.plot(time1,coi[0:-1],'black',linewidth=2,linestyle='-',alpha=0.6)
#ax3.plot(time1,coi,'black',linewidth=2,linestyle='-',alpha=0.6)
ax5.plot([],[],label='95% Significance',linestyle='--',alpha=0.5,color='black')
ax5.set_yscale('log')
ax5.invert_yaxis()
ax5.tick_params(axis='y', labelsize=20)
ax5.set_xticks([0,34])
ax5.set_xticklabels(['09:47:22','09:47:52'],fontsize=20)
ax5.set_ylim([np.min(period),np.max(period)])
ax5.legend()

x_p = ['0.25','0.50','0.75','1.00']
x_scale = len(x_p)

#Plot global wavelet spectrum

ax6.plot(global_ws,period,color=amap(5),linewidth=2,label='Global Wavelet Spectrum')
ax6.plot(global_signif,period,'--',color='orange',linewidth=5,label='95% Significance')
#plt4.set_xticks(range(0,len(global_ws),int(len(global_ws)/2)),labels = x_p)
ax6.set_xticks(ticks=[0.25*np.max(global_ws),0.5*np.max(global_ws),0.75*np.max(global_ws),1.0*np.max(global_ws)],
                labels=x_p,fontsize=20)
ax6.set_ylim([np.min(period),np.max(period)])
ax6.set_yscale('log')
ax6.set_yticklabels([],fontsize=20)
ax6.axhline(period[np.argmax(global_ws)], color=amap(9), linestyle='--',linewidth=4)
ax6.legend(loc='upper right',fontsize=10)
ax6.grid(True,alpha=0.5)
ax6.text(0.03 ,0.4, r'period={:.2f}s'.format(period[np.argmax(global_ws)]),transform=ax6.transAxes,color=amap(9),fontsize=20)
ax6.set_xlabel('Normalize Power',fontsize=20)
plt.savefig("Fig5.eps", format='eps')'''
plt.show()