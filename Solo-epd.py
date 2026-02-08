import pyspedas
from pyspedas import tplot
import matplotlib.pyplot as plt
import pandas as pd
import cdflib
'''epd_vars = pyspedas.projects.solo.epd(trange=['2023-11-9', '2023-11-9'], datatype='step', mode='rates')
tplot(['Magnet_Flux', 'Integral_Flux'])'''
cdf1 = cdflib.CDF('/Users/duan/Desktop/solo_ll02_epd-ept-north-rates_20260118t000529-20260119t000528_v02c.cdf')
print('Variables as List\n{}'.format(cdf1.cdf_info().zVariables))

epoch = cdf1.varget('Epoch')
Bins = cdf1.varget('Prot_Bins_Text')
Pro_flux = cdf1.varget('Prot_Flux')
print('epoch',epoch)
print('Prot_Bins_Text',Bins)
fig = plt.figure(figsize=(16, 8),dpi=300)
ax = fig.gca()
ax.plot(Pro_flux, lw=1)
'''t0_local = pd.Timestamp('2026-01-18 00:05:29')
dt_local = t0_local + pd.to_timedelta(epoch_new, unit='ms')

# 方案B：把毫秒当作 Unix 时间戳（UTC 秒级再乘1000）
dt_utc = pd.to_datetime(epoch[-1]-epoch[0], unit='ms', utc=True).tz_convert(None)  # 转为本地时区的 naive datetime

print(dt_local)

# 你的自定义 epoch 起点（UTC）

#print('\n{}\n{}\n{}'.format(variable,data1,data1.shape))
formatter = mdates.DateFormatter('%H:%M')# 时间坐标（通常为1D）

cb = ax.imshow(data1.T, cmap='jet', vmin=0, vmax=20, origin='lower',extent=(dt_local[0],dt_local[-1], freq[0]/1e3, freq[-1]/1e3))
#ab= ax.imshow(data2.T, cmap='jet', vmin=0, vmax=20, origin='lower')
ax.axis('auto')
ax.set_xlim(mdates.date2num(datetime(2011, 2, 15, 1, 30)),
          mdates.date2num(datetime(2011, 2, 15, 5, 40)))
locator = mdates.SecondLocator(interval =1800)  # 每隔60秒一个主刻度
ax.xaxis.set_major_locator(locator)
ax.xaxis.set_minor_locator(AutoMinorLocator(2))'''
ax.tick_params(axis='both', which='major', labelsize=20)
ax.set_xlim(2000,2100)
ax.set_yscale('log')
ax.set_xlabel('UTC Time',fontsize=25)
ax.set_ylabel('Proton Flux',fontsize=25)
plt.show()
