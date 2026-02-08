from sunpy.net import Fido, attrs as a
import sunpy.timeseries
from astropy.time import Time
from matplotlib.dates import num2date
import sunpy.map
import astropy.units as u
from datetime import datetime, timedelta
import matplotlib.pyplot as plt

import matplotlib as mpl
from astropy.coordinates import SkyCoord
import matplotlib.colors as mcolors
import matplotlib.dates as mdates
import scipy.io as spio
import pytz
from astropy.io import fits
import pandas as pd
import xarray as xr
import numpy as np
from time import strptime, strftime, localtime, mktime
# 1. 打开文件


cmap = mpl.cm.get_cmap("viridis", 10)
smap = mpl.cm.get_cmap("spring", 10)
amap = mpl.cm.get_cmap("cool", 15)
tmap = mpl.cm.get_cmap("winter", 10)
'''results_rhessi = Fido.search(a.Time("2023/01/18", "2023/01/18"),
                      a.Instrument.rhessi)
results_gbm = Fido.search(a.Time("2023/01/18", "2023/01/18"),
                      a.Instrument.gbm)
print(results_rhessi, results_gbm)'''
'''downloaded_files = Fido.fetch(results_rhessi,path='/Users/duan/Desktop/数据/Pulse')
rhessi = sunpy.timeseries.TimeSeries(downloaded_files)
rhessi_cut = rhessi.truncate('2016/10/12 11:50:00', '2016/10/12 12:00:00')
rhessi_cut.plot()'''
'''gbm_file='/Users/duan/Desktop/数据/Pulse/glg_ctime_n1_251125_v00.pha'
gbm = sunpy.timeseries.TimeSeries(gbm_file)
gbm_cut = gbm.truncate('2025/11/25 00:20:00', '2025/11/25 01:30:00')
print(gbm_cut.shape )
fig=plt.figure(figsize=(12,4))
gbm_cut.plot()
plt.legend()
plt.show()'''
aia_131=sunpy.map.Map('/Users/duan/Desktop/aia.lev1.131A_2024_09_23T10_04_30.62Z.image_lev1.fits')
aia_1600 = sunpy.map.Map('/Users/duan/Desktop/aia.lev1.1600A_2024_09_23T10_03_26.13Z.image_lev1.fits')
hxr= spio.readsav('/Users/duan/Desktop/20240923/fig1/hxi_lightcurve_20240923_095800_v10.sav')
curve_1330= spio.readsav('/Users/duan/Desktop/20240923/fig1/inten_total.sav')
goes= xr.open_dataset('/Users/duan/Desktop/sci_exis-l1b-sfxr_g18_d20240923_v0-0-2.nc')
corner = SkyCoord(Tx=825*u.arcsec, Ty=-345*u.arcsec, frame=aia_1600.coordinate_frame)
corner_131 = SkyCoord(Tx=825*u.arcsec, Ty=-345*u.arcsec, frame=aia_131.coordinate_frame)
aia_1600_smap = aia_1600.submap(corner, width=70*u.arcsec, height=75*u.arcsec)
aia_131_smap = aia_131.submap(corner_131, width=70*u.arcsec, height=75*u.arcsec)


fig=plt.figure(figsize=(10,8))
HXI_file='/Users/duan/Desktop/hxi_imgcube_01e01t_20240923_100329_HXI_CLEAN.fits'
HXI_map = sunpy.map.Map(HXI_file)
norm = mcolors.Normalize(vmin=-20, vmax=1200)
ax1 = fig.add_axes([0.15, 0.1, 0.40, 0.35],projection=aia_1600_smap)
ax2 = fig.add_axes([0.5, 0.1, 0.40, 0.35],projection=aia_131_smap)
ax3 = fig.add_axes([0.22, 0.55, 0.61, 0.35])
aia_1600_smap.plot(axes=ax1, norm=norm,cmap='sdoaia1600')
aia_131_smap.plot(axes=ax2, norm=norm,cmap='sdoaia131')

HXI_map.draw_contours(axes=ax1,levels=[0.1*np.max(HXI_map.data),0.25*np.max(HXI_map.data),0.5*np.max(HXI_map.data),0.75*np.max(HXI_map.data)]*HXI_map.unit,colors=smap(1),
    linewidths=2,alpha=0.6      # 线宽
)

lcstr = hxr['lcstr']
sptimes = lcstr['SPTIMES']
exptime = lcstr['EXPTIME']
enebins = lcstr['enebins']
datax = lcstr['data']
databkg = lcstr['databkg']
collindex = lcstr['collindex']
unit = lcstr['unit']

hxitimes = sptimes + 0.5 * exptime
lcs = lcstr['data']
channel_0_data = lcs[0][:, 0]
# 10-20,20-50,50-100,100-300
all_times = np.concatenate(hxitimes)
utc_times = [datetime.utcfromtimestamp(ts).replace(tzinfo=pytz.utc) for ts in all_times]

ax3.plot(utc_times, channel_0_data/np.max(channel_0_data),alpha=0.6, linewidth=1.5,color=smap(1))
ax3.plot(np.linspace(utc_times[15],utc_times[179],248),curve_1330['sum'][0:248]/np.max(curve_1330['sum'][0:248]),color='green',alpha=0.9)
ax4 = ax3.twinx()
ax4.plot(np.linspace(utc_times[0],utc_times[179],715),goes['irradiance_xrsb2'][35883:36598],color='k')
print(utc_times[0], utc_times[179])
ax3.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
'''ax3.plot(np.linspace(35943,37077,len(curve_1600['sum'])),curve_1600['sum'])# 绘制第一个通道
#ax4.plot(np.linspace(0,180,len(goes['irradiance_xrsb2'][800:1000])),goes['irradiance_xrsb2'][800:1000])
ax4.plot(np.linspace(35943,37077,1134),goes['irradiance_xrsb2'][35943:37077])
ax4.set_xlim(35943,37077)
ax4.set_xticks([36000,36200,36400,36600,36800,37000])
ax4.set_xticklabels([pd.to_datetime(goes['time'][36000].values).strftime('%H:%M:%S'),
                     pd.to_datetime(goes['time'][36200].values).strftime('%H:%M:%S'),
                     pd.to_datetime(goes['time'][36400].values).strftime('%H:%M:%S'),
                     pd.to_datetime(goes['time'][36600].values).strftime('%H:%M:%S'),
                     pd.to_datetime(goes['time'][36800].values).strftime('%H:%M:%S'),
                     pd.to_datetime(goes['time'][37000].values).strftime('%H:%M:%S')])'''
#ax4.set_xlim(datetime(9,59,2),datetime(10,17,57))
ax4.set_yscale('log')
ax4.set_ylim(1e-6,1e-5)
ax3.text(0.01,1.02,'$A$',transform=ax3.transAxes,fontsize=22)
ax1.text(0.01,1.02,'$B$',transform=ax1.transAxes,fontsize=22)
ax2.text(0.01,1.02,'$C$',transform=ax2.transAxes,fontsize=22)
ax1.set_title(' ')
ax2.set_title(' ')
ax1.text(0.3,0.9,'AIA 1600$\AA$ 10:03:26 UT',transform=ax1.transAxes,color='white',fontsize=11,alpha=1)
#ax1.text(0.1,0.8,'HXI:10:04:26.731-10:06:06.417 UT',transform=ax1.transAxes,color=smap(1),fontsize=10,alpha=0.6)
ax2.text(0.3,0.9,'AIA 131$\AA$ 10:04:30 UT',transform=ax2.transAxes,color='white',fontsize=11,alpha=1)
ax1.text(0.4,0.05,'$HXI\ 13.0-20.0\ keV$',transform=ax1.transAxes,color=smap(1),fontsize=10,alpha=0.6)
ax3.text(0.02,0.7,'$HXI\ 10-20\ keV$',transform=ax3.transAxes,color=smap(1),fontsize=12,alpha=0.6)
ax3.text(0.02,0.8,'$GOES\ 1-8\ \AA$',transform=ax3.transAxes,color='k',fontsize=12,alpha=1)
ax3.text(0.02,0.9,'$IRIS\ 1330\ \AA$',transform=ax3.transAxes,color='green',fontsize=12,alpha=0.9)
ax1.set_xlabel('Solar X')
ax1.set_ylabel('Solar Y')
ax1.grid(False)
ax4.set_ylabel(r'$(W\ m^{-2})$')
ax2.set_xlabel('Solar X')
ax2.set_ylabel(' ')
ax3.set_ylabel('Normalized Intensity')
ax3.set_xlabel('Time (UT)')
ax2.grid(False)


# 创建布尔掩码
t_start = pd.Timestamp('2024-09-23 09:58:02')
t_end = pd.Timestamp('2024-09-23 10:09:58')

mask = (goes['time'] >= t_start) & (goes['time'] <= t_end)
indices = np.where(mask)[0]
print(f"索引范围: {indices[0]} 到 {indices[-1]}, 共 {len(indices)} 个点")
goes.close()

plt.show()



