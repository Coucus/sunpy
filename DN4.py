import matplotlib.image as mpimg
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
data2=spio.readsav('/Users/duan/Desktop/数据/liting_figure/sfig1/inten_total.sav')
file_path = '/Users/duan/Desktop/数据/liting_figure/sfig1/SRH_6_GHzARs_flux0939UT_2024_08_25.fits'  # 替换为你的 FITS 文件路径
with fits.open(file_path) as hdul:
    # 打印文件信息
    hdul.info()
    # 读取数据
    data = hdul[0].data  # 通常数据存储在第一个 HDU（Header Data Unit）中
    header = hdul[0].header
fig=plt.figure(figsize=(12,10))
ax1=fig.add_axes([0.12,0.6,0.75,0.3])
ax8=fig.add_axes([0.12, 0.2, 0.25, 0.3])
ax9=fig.add_axes([0.37, 0.2, 0.2, 0.3])
ax3=fig.add_axes([0.62, 0.2, 0.25, 0.3])
print(data1.keys(),data2.keys())

ax2 = ax1.twinx()
arr1=np.zeros(292)
arr1[0:67]=data[0:67]
arr1[67:90]=data[66]
arr1[90:292]=data[67:269]
sigma = 3  # 高斯核的标准差
y_smooth = gaussian_filter1d(arr1[17:241], sigma)-np.min(arr1[17:241])
ax1.plot(data2['sum']/np.max(data2['sum']),color='grey',linewidth=3,alpha=0.6,label='$IRIS\ 1330\ \AA$')
ax1.plot(np.linspace(0,900,224),y_smooth/np.max(y_smooth),color=amap(5),linewidth=3,alpha=0.4,
         label='$SRH\ 6.0\ GHz$')
ax2.plot(np.linspace(0,900,780),gaussian_filter1d(data1['data_nc'][34800:35580], sigma),color=Rmap(7)
         ,linewidth=3,alpha=1,label='$GOESR\ 1-8\ \AA$')
ax1.grid(True,alpha=0.4)
ax1.text(330,0.54,'$IRIS\ 1330\ \AA$',fontsize=18,color='grey')
ax1.text(-20,0.6,'$GOESR\ 1-8\ \AA$',fontsize=18,color=Rmap(7))
ax1.text(100,0.22,'$SRH\ 6.0\ GHz$',fontsize=18,color=amap(5),)
ax1.tick_params(axis='x', which='major', labelsize=14)
ax1.tick_params(axis='y', which='major', labelsize=14)
ax2.tick_params(axis='x', which='major', labelsize=14)
ax2.tick_params(axis='y', which='major', labelsize=14)
ax1.set_xticks([0,275,550,825])
ax1.set_xticklabels(['09:40','09:44','09:48','09:52'],fontsize=14)
ax1.set_ylabel('Normalized Intensity',fontsize=16)
ax2.set_ylabel(r'GOES$\ (10^{-6}W\ m^{-2})$',fontsize=16,color=Rmap(7))

ax2.set_yticks([2.6e-6,2.8e-6,3e-6])
ax2.set_yticklabels([r'$2.6$',r'$2.8$',r'$3.0$'],fontsize=14)
ax2.spines['right'].set_color(Rmap(7))
ax2.tick_params(colors=Rmap(7))


colors = ["white", "lightblue", "blue", "darkblue"]
cmap_white_blue = LinearSegmentedColormap.from_list("my_white_blue", colors)


colors = [(1, 1, 1), (0, 0, 1)]  # 白色到蓝色
cmap_name = "white_to_blue"
white_to_blue_cmap = LinearSegmentedColormap.from_list(cmap_name, colors)

#nx = data1['px1']-data1['px0']
#ny = data1['py1']-data1['py0']

start=500
end=620

lc_1 = data2['sum']

lc1_de = lc_1[start:end] - signal.savgol_filter(lc_1[start:end],19,3)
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


ax8.plot(time1,26+lc1_de/0.2,color='grey',linewidth=3,label=r'$1330\ \AA$ Detrended Profile')
ax8.plot(time1,26+0*lc1_de,color='black',linewidth=3,linestyle='--')




#levels = [1e-3,1e-1,5e-1,1e1,5e1,100]

mask = power < sig95
power_masked = np.where(mask, 0, power)

CS = ax8.contourf(time1,period,power_masked)
im = ax8.contourf(CS,cmap='Blues')
ax8.set_xlabel('Time (UT)',fontsize=16)
ax8.set_ylabel('Period (sec)',fontsize=16)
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
ax8.tick_params(axis='y', labelsize=13)
ax8.set_xticks([0,40,80,])
ax8.set_xticklabels(['09:47:15','09:47:50','09:48:25',],fontsize=13)
ax8.set_ylim([np.min(period),np.max(period)])
ax8.legend()

x_p = ['0.25','0.50','0.75','1.00']
x_scale = len(x_p)

#Plot global wavelet spectrum

ax9.plot(global_ws,period,color=amap(5),linewidth=2,label='Global Wavelet Spectrum')
ax9.plot(global_signif,period,'--',color='orange',linewidth=3,label='95% Significance')
#plt4.set_xticks(range(0,len(global_ws),int(len(global_ws)/2)),labels = x_p)
ax9.set_xticks(ticks=[0.25*np.max(global_ws),0.5*np.max(global_ws),0.75*np.max(global_ws),1.0*np.max(global_ws)],
                labels=x_p,fontsize=13)
ax9.set_ylim([np.min(period),np.max(period)])
ax9.set_yscale('log')
ax9.set_yticklabels([],fontsize=13)
ax9.axhline(period[np.argmax(global_ws)], color=amap(9), linestyle='--',linewidth=4)
ax9.text(0.03 ,0.5, r'period={:.2f}s'.format(period[np.argmax(global_ws)]),transform=ax9.transAxes,color=amap(9),fontsize=15)
#ax9.legend(loc='upper right',fontsize=10)
ax9.grid(True,alpha=0.5)

ax9.set_xlabel('Normalized Power',fontsize=16)
ax1.set_xlabel('Time (UT)',fontsize=16)


'''image_paths = [
"/Users/duan/Desktop/0825/MW_spec.png",
]
img = mpimg.imread(image_paths[0])  # 替换为你的图片路径

# 将图片旋转 90 度（逆时针）→ 竖直显示
img_rotated = np.rot90(img,k=3)
ax3.imshow(img_rotated)
ax3.axis('off')'''
file_path = '/Users/duan/Desktop/数据/0825/Sp_data2plot.fits'  # 替换为你的 FITS 文件路径
with fits.open(file_path) as hdul:
    # 打印文件信息
    hdul.info()
    # 读取数据
    data = hdul[0].data
    data1 =hdul[1].data
    data2= hdul[2].data
    # 通常数据存储在第一个 HDU（Header Data Unit）中
print(data1)
ax3.errorbar(data[:,0],data[:,1],yerr=data[:,2],fmt='o',color='skyblue',label='SolSpel 3-24 GHz')
ax3.errorbar(data1[:,0],data1[:,1],yerr=data1[:,2],fmt='o',color='r',label='SRH')
ax3.plot(data2[:,0],data2[:,1],color='black')
ax3.set_xlim(3,12)
ax3.set_ylim(0.8,10)
ax3.set_xscale('log')
ax3.set_yscale('log')
ax3.set_xticks([3,4,6,10])
ax3.set_yticks([1,10])
ax3.set_xticklabels(['3','4','6','10'])
ax3.set_yticklabels(['1','10'])
ax3.set_ylabel('Flux[sfu]',fontsize=16)
ax3.set_xlabel('Freq[GHz]',fontsize=16)
ax3.tick_params(axis='both', labelsize=13)
ax1.text(0.0 ,1.04, r'$A$',transform=ax1.transAxes,color='black',fontsize=24)
ax8.text(0.0 ,1.04, r'$B$',transform=ax8.transAxes,color='black',fontsize=24)
ax3.text(0.0 ,1.04, r'$C$',transform=ax3.transAxes,color='black',fontsize=24)
ax3.yaxis.set_label_position('right')
ax3.legend()
plt.show()