import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec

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

data1 = spio.readsav('/Users/duan/Desktop/数据/liting/fig4/ribbion1.sav')
data2 = spio.readsav('/Users/duan/Desktop/数据/liting/fig4/sli1330_rd1.sav')

fig = plt.figure(figsize=(20, 15))

gs1 = GridSpec(4, 2)
ax1 = plt.subplot(gs1[:2, :])
ax1.text(0.0 ,1.04, r'$(a)$',transform=ax1.transAxes,color='black',fontsize=30)
ax1.text(0.2 ,0.7, r'$L1$',transform=ax1.transAxes,color=cmap(5),fontsize=30)
ax1.text(0.2 ,0.4, r'$L2$',transform=ax1.transAxes,color=smap(1),fontsize=30)
ax2 = plt.subplot(gs1[2:, :])
ax2.text(0.0 ,1.04, r'$(b)$',transform=ax2.transAxes,color='black',fontsize=30)
gs2 = GridSpec(4, 2)
ax3 = plt.subplot(gs2[:2, :2])
ax3.text(0.0 ,1.04, r'$(c)$',transform=ax3.transAxes,color='black',fontsize=30)
ax5 = plt.subplot(gs2[2:, 0])
ax5.text(0.0 ,1.04, r'$(d)$',transform=ax5.transAxes,color='black',fontsize=30)
ax6 = plt.subplot(gs2[2:, 1])

gs1.update(left=0.05, right=0.47,  wspace=0,hspace=-0.4)
gs2.update(left=0.53, right=0.95,  wspace=0,hspace=-0.4)
slice_data = data1['slice'][35:79,450:630]

running_data = data2['sli1330_rd'][35:79,450:630]
ax1.imshow(slice_data,aspect=1.7,vmin=-200,vmax=700,cmap='euvi195')
ax1.plot(np.arange(60,120,1),np.arange(60,120,1)*0+20,color=smap(1),linestyle='--',alpha=0.7,linewidth=3)
ax1.plot(np.arange(60,120,1),np.arange(60,120,1)*0+30,color=cmap(5),linestyle='--',alpha=0.7,linewidth=3)
ax1.set_xticklabels([])
ax1.set_xlabel('Time (UT)',fontsize=20)
ax2.set_xticks([33,102,171])
ax1.set_xticks([33,102,171])
ax1.set_xticklabels(['09:47:00','09:48:00','09:49:00'],fontsize=20)
ax2.set_xticklabels(['09:47:00','09:48:00','09:49:00'],fontsize=20)

ax2.imshow(running_data,aspect=1.7,vmin=-150,vmax=250,cmap='Greys_r')
ax1.invert_yaxis()
ax2.invert_yaxis()
ax2.set_xlabel('Time (UT)',fontsize=20)
ax1.set_yticks([0,15/0.72,30/0.72])
ax1.set_yticklabels(['0','5','10'],fontsize=20)
ax2.set_yticklabels(['0','5','10'],fontsize=20)
ax2.set_yticks([0,15/0.72,30/0.72])
ax1.set_ylabel('Slice (Mm)',fontsize=20)
ax2.set_ylabel('Slice (Mm)',fontsize=20)
ax1.set_title('$SJI$1330 $\AA$',loc='center',fontsize=25)
ax2.set_title('$Running\ Difference$',loc='center',fontsize=25)


lines1 =data1['slice'][65,510:570]
lines2 =data1['slice'][55,510:570]

ax3.plot(np.arange(60,120,1),lines1/np.max(lines1),color=cmap(5),alpha=0.7,marker='o',markersize=9,linewidth=4,label='L1')
ax3.plot(np.arange(60,120,1),lines2/np.max(lines2),color=smap(1),alpha=0.7,marker='^',markersize=9,linewidth=4,label='L2')
ax3.set_ylabel('Normalize Intensity',fontsize=20)
ax3.set_xticks([60,94])
ax3.tick_params(axis='y', labelsize=20)
ax3.set_xticklabels(['09:47:22','09:47:52'],fontsize=20)
ax3.grid(True,alpha=0.5)
ax3.set_xlabel('Time (UT)',fontsize=20)
ax3.legend()
# 设置 ax3 的纵横比与 ax1 相同
ax3.set_aspect(25.6)




#----------------------------------------------------------------





wkpath='/Users/duan/Desktop/数据/liting/fig4/'
colors = ["white", "lightblue", "blue", "darkblue"]
cmap_white_blue = LinearSegmentedColormap.from_list("my_white_blue", colors)
file1=wkpath+'ribbion1.sav'

colors = [(1, 1, 1), (0, 0, 1)]  # 白色到蓝色
cmap_name = "white_to_blue"
white_to_blue_cmap = LinearSegmentedColormap.from_list(cmap_name, colors)
data1 = spio.readsav(file1, python_dict=True, verbose=True)
#nx = data1['px1']-data1['px0']
#ny = data1['py1']-data1['py0']

start=510
end=570

lc_1 = data1['slice'][65,:]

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


ax5.plot(time1,25+lc1_de/25,color=cmap(6),linewidth=3,label='L1 Detrended')
ax5.plot(time1,25+0*lc1_de,color='black',linewidth=3,linestyle='--')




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
#plt.plot(time1,coi[0:-1],'w')
ax5.plot(time1,coi,'black',linewidth=2,linestyle='-',alpha=0.6)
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

ax6.plot(global_ws,period,color=cmap(6),linewidth=5,label='Global Wavelet Spectrum')
ax6.plot(global_signif,period,'--',color='orange',linewidth=5,label='95% Significance')
#plt4.set_xticks(range(0,len(global_ws),int(len(global_ws)/2)),labels = x_p)
ax6.set_xticks(ticks=[0.25*np.max(global_ws),0.5*np.max(global_ws),0.75*np.max(global_ws),1.0*np.max(global_ws)],
                labels=x_p,fontsize=20)
ax6.set_ylim([np.min(period),np.max(period)])
ax6.set_yscale('log')
ax6.set_yticklabels([],fontsize=20)
ax6.axhline(period[np.argmax(global_ws)], color=amap(9), linestyle='--',linewidth=4)
ax6.text(0.03 ,0.4, r'period={:.2f}s'.format(period[np.argmax(global_ws)]),transform=ax6.transAxes,color=amap(9),fontsize=20)
ax6.legend(loc='upper right',fontsize=10)
ax6.grid(True,alpha=0.5)

ax6.set_xlabel('Normalize Power',fontsize=20)
ax5.set_aspect(34.3)
ax6.set_aspect(8760)

fig.subplots_adjust(wspace=0, hspace=0)
plt.savefig("Fig4.eps", format='eps')
plt.show()