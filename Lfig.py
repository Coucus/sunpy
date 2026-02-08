
import matplotlib.patches as patches
import numpy as np
import matplotlib as mpl
import sunpy.visualization.colormaps as cm
from scipy import signal
from waveletFunctions import wavelet, wave_signif
from matplotlib.colors import LinearSegmentedColormap
import scipy.io as spio
import matplotlib.pyplot as plt
cmap = mpl.cm.get_cmap("viridis", 10)
amap = mpl.cm.get_cmap("cool", 15)
mapsav=spio.readsav('/Users/duan/Desktop/20240923/fig3/maps_1400.sav')
curve=spio.readsav('/Users/duan/Desktop/20240923/fig3/inten_npp1.sav')
fig = plt.figure(figsize=(27, 15),dpi=200)
ax1 = fig.add_axes([0.0, 0.6, 0.31, 0.31])
ax2 = fig.add_axes([0.2, 0.6, 0.31, 0.31])
ax3 = fig.add_axes([0.4, 0.6, 0.31, 0.31])
ax4 = fig.add_axes([0.0, 0.22, 0.31, 0.31])
ax5 = fig.add_axes([0.2, 0.22, 0.31, 0.31])
ax6 = fig.add_axes([0.4, 0.22, 0.31, 0.31])
ax7 = fig.add_axes([0.68, 0.6, 0.3, 0.31])
ax8 = fig.add_axes([0.68, 0.22, 0.2, 0.31])
ax9 = fig.add_axes([0.88, 0.22, 0.1, 0.31])
ax1.imshow(np.log10(mapsav['map_1400'][1]),vmin=0,vmax=3.2,cmap='euvi195')
ax2.imshow(np.log10(mapsav['map_1400'][2]),vmin=0,vmax=3.2,cmap='euvi195')
ax3.imshow(np.log10(mapsav['map_1400'][3]),vmin=0,vmax=3.2,cmap='euvi195')
ax4.imshow(np.log10(mapsav['map_1400'][4]),vmin=0,vmax=3.2,cmap='euvi195')
ax5.imshow(np.log10(mapsav['map_1400'][5]),vmin=0,vmax=3.2,cmap='euvi195')
ax6.imshow(np.log10(mapsav['map_1400'][6]),vmin=0,vmax=3.2,cmap='euvi195')
ax7.plot(curve['sum'][90:200]/np.max(curve['sum'][90:200]),color='black',linewidth=3,alpha=0.6)
ax1.set_yticks([0,30])
ax1.set_yticklabels(['-310"','-300"'],fontsize=25)
ax1.set_xticks([11,25,39])
ax1.set_xticklabels([],fontsize=25)
ax2.set_yticks([0,30])
ax2.set_yticklabels(['',''],fontsize=25)
ax2.set_xticks([11,25,39])
ax2.set_xticklabels([],fontsize=25)
ax3.set_yticks([0,30])
ax3.set_yticklabels(['',''],fontsize=25)
ax3.set_xticks([11,25,39])
ax3.set_xticklabels([],fontsize=25)
ax4.set_yticks([0,30])
ax4.set_yticklabels(['-310"','-300"'],fontsize=25)
ax4.set_xticks([11,25,39])
ax4.set_xticklabels(['865"','870"','875"'],fontsize=25)
ax5.set_yticks([0,30])
ax5.set_yticklabels(['',''],fontsize=25)
ax5.set_xticks([11,25,39])
ax5.set_xticklabels(['865"','870"','875"'],fontsize=25)
ax6.set_yticks([0,30])
ax6.set_yticklabels(['',''],fontsize=25)
ax6.set_xticks([11,25,39])
ax6.set_xticklabels(['865"','870"','875"'],fontsize=25)
ax7.set_xticks([0,54,108])
ax7.set_xticklabels(['10:02:40','10:04:54','10:07:08'],fontsize=25)
ax7.set_ylabel('Normalized Intensity',fontsize=25)
wkpath='/Users/duan/Desktop/20240923/fig3/'
colors = ["white", "lightblue", "blue", "darkblue"]
cmap_white_blue = LinearSegmentedColormap.from_list("my_white_blue", colors)
file1=wkpath+'inten_npp1.sav'

colors = [(1, 1, 1), (0, 0, 1)]  # 白色到蓝色
cmap_name = "white_to_blue"
white_to_blue_cmap = LinearSegmentedColormap.from_list(cmap_name, colors)
data1 = spio.readsav(file1, python_dict=True, verbose=True)
#nx = data1['px1']-data1['px0']
#ny = data1['py1']-data1['py0']

start=90
end=200

lc_1 = data1['sum']

lc1_de = lc_1[start:end] - signal.savgol_filter(lc_1[start:end],15,3)
nrange = len(lc_1)

variance = np.std(lc1_de)**2

#begin wavelet analysis
dt = 2.4 #sec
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


ax8.plot(time1,40+lc1_de/10,color='k',linewidth=3,label='L1 Detrended',alpha=0.6)
ax8.plot(time1,40+0*lc1_de,color='black',linewidth=3,linestyle='--')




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
#plt.plot(time1,coi[0:-1],'w')
ax8.plot(time1,coi,'black',linewidth=2,linestyle='-',alpha=0.6)
ax8.plot([],[],label='95% Significance',linestyle='--',alpha=0.5,color='black')
ax8.set_yscale('log')
ax8.invert_yaxis()
ax8.tick_params(axis='y', labelsize=20)
ax8.set_xticks([0,54])
ax8.set_xticklabels(['10:02:40','10:04:54',],fontsize=20)
ax8.set_ylim([np.min(period),np.max(period)])
ax8.legend()

x_p = ['0.25','0.50','0.75','1.00']
x_scale = len(x_p)

#Plot global wavelet spectrum

ax9.plot(global_ws,period,color='k',linewidth=3,label='Global Wavelet Spectrum',alpha=0.6)
ax9.plot(global_signif,period,'--',color='orange',linewidth=5,label='95% Significance')
#plt4.set_xticks(range(0,len(global_ws),int(len(global_ws)/2)),labels = x_p)
ax9.set_xticks(ticks=[0.25*np.max(global_ws),0.5*np.max(global_ws),0.75*np.max(global_ws),1.0*np.max(global_ws)],
             labels=x_p,fontsize=15)
ax9.set_ylim([np.min(period),np.max(period)])
ax9.set_yscale('log')
ax9.set_yticklabels([],fontsize=20)
ax9.axhline(period[np.argmax(global_ws)], color=amap(9), linestyle='--',linewidth=4)
ax9.text(0.03 ,0.32, r'{:.2f}s'.format(period[np.argmax(global_ws)]),transform=ax9.transAxes,color=amap(9),fontsize=20)
ax9.legend(loc='upper right',fontsize=10)
ax9.grid(True,alpha=0.5)

ax9.set_xlabel('Normalized Power',fontsize=20)
'''ax8.set_aspect(34.3)
ax9.set_aspect(8760)'''

fig.subplots_adjust(wspace=0, hspace=0)
ax1.invert_yaxis()
ax2.invert_yaxis()
ax3.invert_yaxis()
ax4.invert_yaxis()
ax5.invert_yaxis()
ax6.invert_yaxis()
ax1.set_ylabel('Solar Y',fontsize=30)
ax4.set_ylabel('Solar Y',fontsize=30)
ax4.set_xlabel('Solar X',fontsize=30)
ax5.set_xlabel('Solar X',fontsize=30)
ax6.set_xlabel('Solar X',fontsize=30)
rect1 = patches.Rectangle((7.8,5.9), 7, 7, linewidth=3, edgecolor='white', facecolor='none')
#rect2 = patches.Rectangle((28, 10), 4, 6, linewidth=3, edgecolor=amap(5), facecolor='none')
ax1.add_patch(rect1)
rect1 = patches.Rectangle((7.8,5.9), 7, 7, linewidth=3, edgecolor='white', facecolor='none')
ax2.add_patch(rect1)
ax2.arrow(19, 15, 2, 6,
         head_width=2,    # 箭头头部宽度
         head_length=2,   # 箭头头部长度
         fc='orange',           # 填充颜色
         ec='orange',         # 边缘颜色
         linewidth=4,
         length_includes_head=True)
ax3.arrow(20, 16, 1, 8,
         head_width=2,    # 箭头头部宽度
         head_length=2,   # 箭头头部长度
         fc='orange',           # 填充颜色
         ec='orange',         # 边缘颜色
         linewidth=4,
         length_includes_head=True)
ax4.arrow(20, 22, 1, 8,
         head_width=2,    # 箭头头部宽度
         head_length=2,   # 箭头头部长度
         fc='orange',           # 填充颜色
         ec='orange',         # 边缘颜色
         linewidth=4,
         length_includes_head=True)
ax6.arrow(20, 30, 0, 8,
         head_width=2,    # 箭头头部宽度
         head_length=2,   # 箭头头部长度
         fc='orange',           # 填充颜色
         ec='orange',         # 边缘颜色
         linewidth=4,
         length_includes_head=True)
rect1 = patches.Rectangle((7.8,5.9), 7, 7, linewidth=3, edgecolor='white', facecolor='none')
ax3.add_patch(rect1)
rect1 = patches.Rectangle((7.8,5.9), 7, 7, linewidth=3, edgecolor='white', facecolor='none')
ax4.add_patch(rect1)
rect1 = patches.Rectangle((7.8,5.9), 7, 7, linewidth=3, edgecolor='white', facecolor='none')
ax5.add_patch(rect1)
rect1 = patches.Rectangle((7.8,5.9), 7, 7, linewidth=3, edgecolor='white', facecolor='none')
ax6.add_patch(rect1)
ax1.tick_params(axis='both', which='major', length=5,width=2)
ax2.tick_params(axis='both', which='major', length=5,width=2)
ax3.tick_params(axis='both', which='major', length=5,width=2)
ax4.tick_params(axis='both', which='major', length=5,width=2)
ax5.tick_params(axis='both', which='major', length=5,width=2)
ax6.tick_params(axis='both', which='major', length=5,width=2)
ax7.tick_params(axis='both', which='major', length=5,width=2,labelsize=20)
ax7.grid(True,alpha=0.4)

ax1.text(0.01 ,1.02, r'$A$',transform=ax1.transAxes,fontsize=40)
ax2.text(0.01 ,1.02, r'$B$',transform=ax2.transAxes,fontsize=40)
ax3.text(0.01 ,1.02, r'$C$',transform=ax3.transAxes,fontsize=40)
ax4.text(0.01 ,1.02, r'$D$',transform=ax4.transAxes,fontsize=40)
ax5.text(0.01 ,1.02, r'$E$',transform=ax5.transAxes,fontsize=40)
ax6.text(0.01 ,1.02, r'$F$',transform=ax6.transAxes,fontsize=40)
ax7.text(0.01 ,1.02, r'$G$',transform=ax7.transAxes,fontsize=40)
ax8.text(0.01 ,1.02, r'$H$',transform=ax8.transAxes,fontsize=40)


ax1.text(0.5 ,0.05, '10:03:10 UT',transform=ax1.transAxes,color='white',fontsize=26)
ax2.text(0.5 ,0.05, '10:03:17 UT',transform=ax2.transAxes,color='white',fontsize=26)
ax3.text(0.5 ,0.05, '10:03:24 UT',transform=ax3.transAxes,color='white',fontsize=26)
ax4.text(0.5 ,0.05, '10:03:31 UT',transform=ax4.transAxes,color='white',fontsize=26)
ax5.text(0.5 ,0.05, '10:03:39 UT',transform=ax5.transAxes,color='white',fontsize=26)
ax6.text(0.5 ,0.05, '10:03:46 UT',transform=ax6.transAxes,color='white',fontsize=26)
plt.show()