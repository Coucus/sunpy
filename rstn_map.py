# -*- coding: utf-8 -*-
"""
Created on Fri Dec 12 16:42:11 2025

@author: Administrator
"""

import solnet
import solnet.plot
from matplotlib import pyplot as plt
from scipy.stats import scoreatpercentile as percentile
import matplotlib.dates as mdates
from matplotlib.colors import LinearSegmentedColormap
from datetime import datetime, timedelta
from matplotlib.ticker import AutoMinorLocator
import matplotlib.colors as mcolors
import matplotlib as mpl
cmap = mpl.cm.get_cmap("viridis", 10)
smap = mpl.cm.get_cmap("spring", 10)
amap = mpl.cm.get_cmap("cool", 15)
tmap = mpl.cm.get_cmap("winter", 10)
# 读取文件
srs = solnet.load_srs_data('/Users/duan/Desktop/LM140320.SRS.gz')

t = srs.datetime_range
f = srs.freq_range
d = srs.data

formatter = mdates.DateFormatter('%H:%M')

fig = plt.figure(figsize=(7.5,4.5),dpi=200)
ax = fig.gca()

cb = ax.imshow(d.T, cmap='jet', vmin=90, vmax=140, origin='lower',
               extent=(mdates.date2num(t[0]), mdates.date2num(t[-1]), f[0]/1e6, f[-1]/1e6))

# fig.colorbar(cb, ax=ax, label='PSD [dB]')
ax.xaxis_date()
ax.xaxis.set_major_formatter(formatter)
ax.axis('auto')

ax.set_xlim(mdates.date2num(datetime(2014, 3, 20, 3, 52)),
          mdates.date2num(datetime(2014, 3, 20, 4, 10)))

# ax.set_ylim(25, 180)
#= ax.set_yscale('log')

ax.set_xlabel('UTC Time')
ax.set_ylabel('Frequency [MHz]')
ax.set_title(f"{srs.site}  {t[len(t)//2].strftime('%Y-%m-%d')}")
locator = mdates.SecondLocator(interval =180)  # 每隔60秒一个主刻度
ax.xaxis.set_major_locator(locator)
ax.xaxis.set_minor_locator(AutoMinorLocator(2))
x0 = mdates.date2num(datetime(2014, 3, 20, 3, 56,0))# 次刻度
ax.axvline(x=x0, color=smap(1), linestyle='--', linewidth=2)
x1 = mdates.date2num(datetime(2014, 3, 20, 4, 1,40))# 次刻度
ax.axvline(x=x1, color=smap(1), linestyle='--', linewidth=2)
x2 = mdates.date2num(datetime(2014, 3, 20, 3, 54,30))
ax.text(x2, 80, '$t_{start}$', fontsize=20, color=smap(1), ha='center', va='bottom',)
x3 = mdates.date2num(datetime(2014, 3, 20, 4, 2,50))
ax.text(x3, 80, '$t_{end}$', fontsize=20, color=smap(1), ha='center', va='bottom',)
ax.annotate(' ',
            xy=(mdates.date2num(datetime(2014, 3, 20, 4, 1,40)), 140),  # 箭头指向
            xytext=(mdates.date2num(datetime(2014, 3, 20, 3, 55,50)), 138),  # 文本位置
            arrowprops=dict(arrowstyle='<->', color=smap(1), lw=2),
            ha='left')
ax.annotate('Harmonic',
            xy=(x0, 110),  # 箭头指向
            xytext=(mdates.date2num(datetime(2014, 3, 20, 3, 52,50)), 100),  # 文本位置
            arrowprops=dict(arrowstyle='->', color='white', lw=2),
            fontsize=12,  # 文本大小：数字（pt）或字符串如 'large'
            color='white')
ax.annotate('Fundamental',
            xy=(x0, 60),  # 箭头指向
            xytext=(mdates.date2num(datetime(2014, 3, 20, 3, 52,10)), 50),  # 文本位置
            arrowprops=dict(arrowstyle='->', color='white', lw=2),
            fontsize=12,  # 文本大小：数字（pt）或字符串如 'large'
            color='white')
ax.annotate('Start Frequency',
            xy=(mdates.date2num(datetime(2014, 3, 20, 3, 56,30)), 63),  # 箭头指向
            xytext=(mdates.date2num(datetime(2014, 3, 20, 3, 56,30)), 80),  # 文本位置
            arrowprops=dict(arrowstyle='->', color=smap(9), lw=2),
            fontsize=12,  # 文本大小：数字（pt）或字符串如 'large'
            color=smap(9))
ax.annotate('End Frequency',
            xy=(x1, 42),  # 箭头指向
            xytext=(mdates.date2num(datetime(2014, 3, 20, 4, 1,50)), 60),  # 文本位置
            arrowprops=dict(arrowstyle='->', color=smap(9), lw=2),
            fontsize=12,  # 文本大小：数字（pt）或字符串如 'large'
            color=smap(9))
ax.text(mdates.date2num(datetime(2014, 3, 20, 3, 58,40)), 145, 'Duration', fontsize=19, color=smap(1), ha='center', va='bottom',)
ax.set_ylim(25, 160)
plt.tight_layout()
# plt.savefig("D:/event/统计数据/各事件具体信息/20250110/rstn.png")
plt.show()    






