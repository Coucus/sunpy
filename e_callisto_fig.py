# -*- coding: utf-8 -*-
"""
Created on Mon Mar  3 20:05:06 2025

@author: DELL
"""

#-----------------------------------------------------------------------------

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.dates import date2num, DateFormatter, SecondLocator
from astropy.io import fits
from datetime import datetime
from datetime import timedelta
from matplotlib.ticker import AutoMinorLocator
import matplotlib.dates as mdates
import os

def Digit2Voltage(d):
    return d / 255.0 * 2500.0

# 文件路径
myfile = 'E:/event/20230508/data/radio/GERMANY-DLR_20230508_081500_62.fit.gz'

# 打开 FITS 文件
hdu = fits.open(myfile)
header = hdu[0].header
data = hdu[0].data.astype(np.float32)
time = hdu[1].data[0][0].astype(np.float32)
f0 = hdu[1].data[0][1].astype(np.float32)
rows = f0.shape[0]
frequency = f0[:]  # 去掉低频的10个通道
frequency = frequency
hdu.close()

# 时间和频率的起始信息
start_time_str = header['TIME-OBS']
hh = int(header['TIME-OBS'].split(":")[0])
mm = int(header['TIME-OBS'].split(":")[1])
ss = float(header['TIME-OBS'].split(":")[2])

start_time = hh * 3600 + mm * 60 + ss  # 转换为秒

# 将时间字符串转换为 datetime 对象
start_datetime = datetime.strptime(start_time_str, "%H:%M:%S.%f")
end_time_str = header['TIME-END']
end_datetime = datetime.strptime(end_time_str, "%H:%M:%S")

# 计算时间轴
time_axis = np.linspace(date2num(start_datetime), date2num(end_datetime), data.shape[1])


dref = data - np.min(data)
dB = Digit2Voltage(dref) / 25.4  # 转换为 dB
dB_median = np.median(dB, axis=1, keepdims=True)

# 绘图
fig, ax = plt.subplots(figsize=(15, 8), dpi=300)

# 设置 x 轴的日期格式为时分秒
date_format = DateFormatter('%H:%M:%S')
plt.gca().xaxis.set_major_formatter(date_format)

# 设置绘图范围
vmin = -1
vmax = 12
plt.imshow(dB - dB_median, 
           aspect="auto", 
           cmap="gnuplot2",
           extent=[time_axis[0], time_axis[-1], frequency[-1], frequency[0]],
           norm=plt.Normalize(vmin, vmax), interpolation='none')

# # # # # 设置 x 轴和 y 轴的显示范围,即改时间和频率范围
# plt.xlim(date2num(datetime.strptime("19:24:00", "%H:%M:%S")), date2num(datetime.strptime("19:29:00", "%H:%M:%S")))
# plt.ylim(45, 80)

# 设置刻度
locator = mdates.SecondLocator(interval=60)  # 每隔60秒一个主刻度
ax.xaxis.set_major_locator(locator)
ax.xaxis.set_minor_locator(AutoMinorLocator(6))  # 次刻度

# 添加颜色条和标签
plt.colorbar(label="dB above background")
plt.xlabel("Time [UT]", fontsize=15)
plt.ylabel("Frequency [MHz]", fontsize=15)
fnam = os.path.basename(myfile)  # 提取文件名作为title, 可注销掉下面一行即
plt.title(fnam, fontsize=16)
plt.tick_params(labelsize=14)

# # 显示图像
plt.show()

# # # 保存图像
plt.savefig('E:/event/data/viridis_none.png', dpi=300, bbox_inches='tight', pad_inches=0.1)





