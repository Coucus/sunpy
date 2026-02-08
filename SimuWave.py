import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
import matplotlib.patches as patches
import numpy as np
import pandas as pd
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
data1  = pd.read_csv('/Users/duan/Desktop/mrrate_detrend.csv')

start=1
end=321

lc_1 = data1.iloc[:,1]

lc1_de = lc_1
nrange = len(lc_1)

variance = np.std(lc1_de)**2

#begin wavelet analysis
dt = 1.1461 #sec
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
fig= plt.figure(figsize=(12,6))
ax3 = fig.add_subplot(1,2,1)
ax4 = fig.add_subplot(1,2,2)

ax3.plot(time1,21+lc1_de*5000,color=cmap(7),linewidth=3,label='L1 Detrended')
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
plt.show()