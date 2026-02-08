
import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter1d
import numpy as np
from astropy.io import fits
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
Rmap = mpl.cm.get_cmap("BrBG", 10)
data1=spio.readsav('/Users/duan/Desktop/数据/liting_figure/sfig1/GOESR18_20240825xrsf.sav')
colors = ["white", "lightblue", "blue", "darkblue"]
cmap_white_blue = LinearSegmentedColormap.from_list("my_white_blue", colors)


colors = [(1, 1, 1), (0, 0, 1)]  # 白色到蓝色
cmap_name = "white_to_blue"
white_to_blue_cmap = LinearSegmentedColormap.from_list(cmap_name, colors)

#nx = data1['px1']-data1['px0']
#ny = data1['py1']-data1['py0']
fig=plt.figure(figsize=(10,10))
ax8=fig.add_axes([0.12, 0.15, 0.38, 0.3])
ax9=fig.add_axes([0.5, 0.15, 0.37, 0.3])
start=0
end=80
print(data1.keys())
lc_1 = data1['data_nc']

lc1_de = lc_1[start:end]-signal.savgol_filter(lc_1[start:end],19,3)
nrange = len(lc_1)

variance = np.std(lc1_de)**2

#begin wavelet analysis
dt = 3 #sec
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


ax8.plot(time1,26+lc1_de,color='grey',linewidth=3,label=r'$1330\ \AA$ Profile')
ax8.plot(time1,26+0*lc1_de,color='black',linewidth=3,linestyle='--')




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
#ax8.plot(time1,coi[0:-1],'black',linewidth=2,linestyle='-',alpha=0.6)
ax8.plot(time1,coi,'black',linewidth=2,linestyle='-',alpha=0.6)
ax8.plot([],[],label='95% Significance',linestyle='--',alpha=0.5,color='black')
ax8.set_yscale('log')
ax8.invert_yaxis()
ax8.tick_params(axis='y', labelsize=20)
ax8.set_xticks([0,80])
ax8.set_xticklabels(['0','240'],fontsize=16)
ax8.set_ylim([np.min(period),np.max(period)])
ax8.legend()

x_p = ['0.25','0.50','0.75','1.00']
x_scale = len(x_p)

#Plot global wavelet spectrum

ax9.plot(global_ws,period,color=amap(5),linewidth=2,label='Global Wavelet Spectrum')
ax9.plot(global_signif,period,'--',color='orange',linewidth=3,label='95% Significance')
#plt4.set_xticks(range(0,len(global_ws),int(len(global_ws)/2)),labels = x_p)
ax9.set_xticks(ticks=[0.25*np.max(global_ws),0.5*np.max(global_ws),0.75*np.max(global_ws),1.0*np.max(global_ws)],
                labels=x_p,fontsize=16)
ax9.set_ylim([np.min(period),np.max(period)])
ax9.set_yscale('log')
ax9.set_yticklabels([],fontsize=20)
ax9.axhline(period[np.argmax(global_ws)], color=amap(9), linestyle='--',linewidth=4)
ax9.text(0.03 ,0.4, r'period={:.2f}s'.format(period[np.argmax(global_ws)]),transform=ax9.transAxes,color=amap(9),fontsize=20)
ax9.legend(loc='upper right',fontsize=10)
ax9.grid(True,alpha=0.5)

ax9.set_xlabel('Normalized Power',fontsize=20)

ax8.text(0.0 ,1.04, r'$b$',transform=ax8.transAxes,color='black',fontsize=30)

plt.show()
