# -*- coding: utf-8 -*-
"""
Created on Wed Mar 26 17:42:35 2025

@author: sun
"""

import matplotlib.pyplot as plt
import numpy as np
from scipy import signal
from waveletFunctions import wavelet, wave_signif
from matplotlib.gridspec import GridSpec
from matplotlib.colors import LinearSegmentedColormap

import scipy.io as spio
import matplotlib.ticker as ticker
import matplotlib as mpl
cmap = mpl.cm.get_cmap("Blues", 100)
wkpath='/Volumes/Seagate Backup Plus Drive/IRIS_highcadenceribbon/20251109/'

file1=wkpath+'inten_n1.sav'

colors = [(1, 1, 1), (0, 0, 1)]  # 白色到蓝色
cmap_name = "white_to_blue"
white_to_blue_cmap = LinearSegmentedColormap.from_list(cmap_name, colors)
data1 = spio.readsav(file1, python_dict=True, verbose=True)
#nx = data1['px1']-data1['px0']
#ny = data1['py1']-data1['py0']
print(len(data1['sum']))
start=4
end=1400
lc_1 = data1['sum']

lc1_de = lc_1[start:end] - signal.savgol_filter(lc_1[start:end],15,3)
nrange = len(lc_1)

variance = np.std(lc1_de)**2

#begin wavelet analysis
dt =2.43 #sec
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

fig = plt.figure(figsize=(9,7))
plt.tight_layout()
gs = GridSpec(2,3, hspace=0,wspace=0)
plt.subplots_adjust(left=0.1,bottom=0.1,right=0.9,top=0.95,wspace=0,hspace=0)

ax1 = plt.subplot(gs[0,0:2])

#ax1.plot(time1,lc_de[start:end],color='k')
ax1.plot(time1,lc_1[start:end],color='r',label='prim')
ax1.plot(time1,lc1_de,color='b',linestyle = 'dashed',label='detrended')
font = {'family': 'Dutch801 Rm BT', 'weight': 'normal', 'size': 12}
legend = plt.legend(prop=font,loc='upper right')
xs = ['15:24','15:25','15:26','15:27','15:28','15:29']
x_scale = len(xs)


plt.ylabel('Integral Intensity',fontsize=12)
#plt.xticks(range(0,len(time1),int(len(time1)/2)),labels = xs)

#ax = plt.gca()
#ax1.text(0.1,480000,str('(a)'),font='Dutch801 Rm BT',fontsize=12,color='k')
#ax1.text(200,480000,str('L1'),font='Dutch801 Rm BT',fontsize=12,color='r')

plt3 = plt.subplot(gs[1,0:2])
#levels = [1e-3,1e-1,5e-1,1e1,5e1,100]

mask = power < sig95
power_masked = np.where(mask, 0, power)
CS = plt.contourf(time1,period,power_masked)
im = plt.contourf(CS,cmap='Blues')
plt.xlabel('Time (UT)',fontsize=12)
plt.ylabel('Period (sec)',fontsize=12)
#plt.title('Wavelet Spectrum')
#plt3.text(9.0,200,str('(b)'),font='Dutch801 Rm BT',fontsize=12,color='k')



#95 significance level
plt.contour(time1,period,sig95,[-99,1],colors='w',linestyle=':',alpha=0.5)
#plt.plot(time1,coi[0:-1],'w')
plt.plot(time1,coi,'black',linewidth=2,linestyle='--',alpha=0.5)

plt3.set_yscale('log')
plt3.invert_yaxis()

plt.ylim([np.min(period),np.max(period)])
ax = plt.gca()
#ax.set_xticks(range(0,len(time1),int(len(time1)/6)),labels = xs)
#plt3.ticklabel_format(axis='y',style='plain')



x_p = ['0.25','0.50','0.75','1.00']
x_scale = len(x_p)

#Plot global wavelet spectrum
plt4 = plt.subplot(gs[1,-1])
plt.plot(global_ws,period,color='k')
plt.plot(global_signif,period,'--',color='orange')
#plt4.set_xticks(range(0,len(global_ws),int(len(global_ws)/2)),labels = x_p)
plt4.set_xticks(ticks=[0.25*np.max(global_ws),0.5*np.max(global_ws),0.75*np.max(global_ws),1.0*np.max(global_ws)],
                labels=x_p,fontsize=12)
plt.xlabel('Normalized Power',fontsize=12)
#plt.ylabel('Period (s)')
plt.title('$Global$',fontsize=12)
plt.xlim([0,1.1*np.max(global_ws)])
plt.ylim([np.min(global_ws),np.max(global_ws)])
plt4.set_yscale('log')
#plt4.text(5000000,200,str('(c)'),font='Dutch801 Rm BT',fontsize=12,color='k')
#plt4.text(20000000,200,r'95.0$\%$',font='Dutch801 Rm BT',fontsize=12,color='orange')
plt4.axhline(period[np.argmax(global_ws)], color='b', linestyle='--',linewidth=4)
plt4.text(0.03 ,0.4, r'period={:.2f}s'.format(period[np.argmax(global_ws)]),transform=plt4.transAxes,color='b',fontsize=20)
plt4.invert_yaxis()
plt.ylim([np.min(period),np.max(period)])


ax = plt.gca().yaxis
ax.set_major_formatter(ticker.ScalarFormatter())
plt4.ticklabel_format(axis='y',style='plain')
plt.yticks([])
plt.show()