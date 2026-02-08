import matplotlib.pyplot as plt
import numpy as np
from scipy import signal
from waveletFunctions import wavelet, wave_signif
from matplotlib.gridspec import GridSpec
from matplotlib.colors import LinearSegmentedColormap

import scipy.io as spio
import matplotlib.ticker as ticker
import matplotlib as mpl
cmap = mpl.cm.get_cmap("viridis", 10)
smap = mpl.cm.get_cmap("spring", 10)
amap = mpl.cm.get_cmap("cool", 15)
tmap = mpl.cm.get_cmap("winter", 10)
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

fig = plt.figure(figsize=(12,8))
ax1 = plt.subplot2grid((4,3), (0,0), colspan=2, rowspan=2)
#ax1.plot(time1,lc_1[start:end],color=tmap(3),linewidth=2,label='Original')


ax1.set_ylabel('Normalized Intensity',fontsize=20)
ax1.legend(fontsize=12)
ax1.set_xlim(0,end-start)
ax1.grid(True,alpha=0.5)
ax1.set_xticklabels([])


#levels = [1e-3,1e-1,5e-1,1e1,5e1,100]

mask = power < sig95
power_masked = np.where(mask, 0, power)
ax2 = plt.subplot2grid((4,3), (2,0), colspan=2, rowspan=2)
CS = ax2.contourf(time1,period,power_masked)
im = ax2.contourf(CS,cmap='Blues')
ax2.set_xlabel('Time (UT)',fontsize=20)
ax2.set_ylabel('Period (sec)',fontsize=20)
#plt.title('Wavelet Spectrum')
#plt3.text(9.0,200,str('(b)'),font='Dutch801 Rm BT',fontsize=12,color='k')



#95 significance level
ax2.contour(time1,period,sig95,[-99,1],colors='black',alpha=0.5,linestyles='--',)
ax2.contourf(time1,period,sig95,[-99,1],colors='w',alpha=1,)
#plt.plot(time1,coi[0:-1],'w')
ax2.plot(time1,coi,'black',linewidth=2,linestyle='-',alpha=0.6)
ax2.plot([],[],label='95% Significance',linestyle='--',alpha=0.5,color='black')
ax2.plot(time1,25+lc1_de/25,color=cmap(6),linewidth=2,label='Detrended')
ax2.plot(time1,lc1_de,color=cmap(6),linewidth=2,label='Detrended')
ax2.set_yscale('log')
ax2.invert_yaxis()

ax2.set_ylim([np.min(period),np.max(period)])
ax2.set_xticks([0,34])
ax2.set_xticklabels(['09:47:22','09:47:52'],fontsize=16)
ax2.legend(fontsize=12)
ax3 = plt.subplot2grid((4,3), (2,2), colspan=1, rowspan=2)
x_p = ['0.25','0.50','0.75','1.00']
x_scale = len(x_p)

#Plot global wavelet spectrum

ax3.plot(global_ws,period,color=cmap(6),linewidth=3,label='Global Wavelet Spectrum')
ax3.plot(global_signif,period,'--',color='orange',linewidth=3,label='95% Significance')
#plt4.set_xticks(range(0,len(global_ws),int(len(global_ws)/2)),labels = x_p)
ax3.set_xticks(ticks=[0.25*np.max(global_ws),0.5*np.max(global_ws),0.75*np.max(global_ws),1.0*np.max(global_ws)],
                labels=x_p,fontsize=12)
ax3.set_ylim([np.min(period),np.max(period)])
ax3.set_yscale('log')
ax3.legend(loc='upper right',fontsize=12)
ax3.grid(True,alpha=0.5)
ax3.set_xlabel('Normalized Power',fontsize=20)
print(period[np.argmax(global_ws)])
plt.subplots_adjust(hspace=0,wspace=0)
plt.show()