import cdflib
from matplotlib.ticker import AutoMinorLocator
import numpy as np
from datetime import datetime, timezone
from matplotlib.colors import LogNorm
import matplotlib.pyplot as plt
import pandas as pd
from cdflib.epochs_astropy import CDFAstropy
import astropy.units as u
import matplotlib.dates as mdates
from matplotlib.colors import LinearSegmentedColormap
from datetime import datetime, timedelta
file = r'/Users/duan/Desktop/stereo_level2_swaves_20110215_v02.cdf'
cdf1 = cdflib.CDF(file)
print('Variables as List\n{}'.format(cdf1.cdf_info().zVariables))
variable = ('avg_intens_behind')
data1 = cdf1.varget(variable)
data2 = cdf1.varget('avg_intens_ahead')
epoch = cdf1.varget('Epoch')
epoch_new=epoch-epoch[0]
freq = cdf1.varget('frequency')
print('epoch_new',epoch_new)
t0_local = pd.Timestamp('2011-02-15 00:00:00')
dt_local = t0_local + pd.to_timedelta(epoch_new, unit='ms')

# 方案B：把毫秒当作 Unix 时间戳（UTC 秒级再乘1000）
dt_utc = pd.to_datetime(epoch[-1]-epoch[0], unit='ms', utc=True).tz_convert(None)  # 转为本地时区的 naive datetime

print(dt_local)

# 你的自定义 epoch 起点（UTC）

#print('\n{}\n{}\n{}'.format(variable,data1,data1.shape))
formatter = mdates.DateFormatter('%H:%M')# 时间坐标（通常为1D）
fig = plt.figure(figsize=(16, 8),dpi=300)
ax = fig.gca()
cb = ax.imshow(data1.T, cmap='jet', vmin=0, vmax=20, origin='lower',extent=(dt_local[0],dt_local[-1], freq[0]/1e3, freq[-1]/1e3))
#ab= ax.imshow(data2.T, cmap='jet', vmin=0, vmax=20, origin='lower')
ax.axis('auto')
ax.set_xlim(mdates.date2num(datetime(2011, 2, 15, 1, 30)),
          mdates.date2num(datetime(2011, 2, 15, 5, 40)))
locator = mdates.SecondLocator(interval =1800)  # 每隔60秒一个主刻度
ax.xaxis.set_major_locator(locator)
'''ax.xaxis.set_minor_locator(AutoMinorLocator(2))'''
ax.tick_params(axis='both', which='major', labelsize=20)
ax.set_yscale('log')
ax.set_ylim(1,16)
ax.set_xlabel('UTC Time',fontsize=25)
ax.set_ylabel('Frequency [MHz]',fontsize=25)
plt.show()