# -*- coding: utf-8 -*-
"""
Created on Tue Mar 11 16:58:37 2025

@author: DELL
"""

import matplotlib
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.dates import date2num, DateFormatter, SecondLocator
from astropy.io import fits
from datetime import datetime
from datetime import timedelta
from matplotlib.ticker import AutoMinorLocator
import matplotlib.dates as mdates
import os
import rebin
import matplotlib.cm as mplcm
from matplotlib.ticker import MultipleLocator
from matplotlib.ticker import MultipleLocator, ScalarFormatter, NullFormatter


def Digit2Voltage(d):
    return d / 255.0 * 2500.0
def e_Callisto_map(fig, x0, y0, x, y, w, h, myfile, vmin, vmax, t11, t22, f11, f22, labelbottom=True, bottom=True, labelleft=True, left=True):
    hdu = fits.open(myfile)
    header = hdu[0].header
    
    data = hdu[0].data.astype(np.float32)
    time = hdu[1].data[0][0].astype(np.float32)
    f0 = hdu[1].data[0][1].astype(np.float32)
    rows = f0.shape[0]
    frequency = f0[:-10]  # 去掉低频的10个通道
    hdu.close()

    start_time_str = header['TIME-OBS']
    hh = int(header['TIME-OBS'].split(":")[0])
    mm = int(header['TIME-OBS'].split(":")[1])
    ss = float(header['TIME-OBS'].split(":")[2])

    start_time = hh * 3600 + mm * 60 + ss  # 转换为秒

    start_datetime = datetime.strptime(start_time_str, "%H:%M:%S.%f")
    end_time_str = header['TIME-END']
    end_datetime = datetime.strptime(end_time_str, "%H:%M:%S")

    time_axis = np.linspace(date2num(start_datetime), date2num(end_datetime), data.shape[1])

    dref = data - np.min(data)
    dB = Digit2Voltage(dref) / 25.4  # 转换为 dB
    dB_median = np.median(dB, axis=1, keepdims=True)

    ax = fig.add_axes([x/x0, y/y0, w/x0, h/y0])
    
    # 设置 x 轴的日期格式为时分秒
    date_format = DateFormatter('%H:%M:%S')
    plt.gca().xaxis.set_major_formatter(date_format)
    
    ax.imshow(dB - dB_median, 
              aspect="auto", 
              cmap="gnuplot2",
              extent=[time_axis[0], time_axis[-1], frequency[-1], frequency[0]],
              norm=plt.Normalize(vmin, vmax), interpolation='none')

    # ax.set_xlabel("Time [UT]", fontsize=15)
    # ax.set_ylabel("Frequency [MHz]", fontsize=15)

    fnam = os.path.basename(myfile)
    # # ax.set_title(fnam, fontsize=16)
    ax.tick_params(labelsize=14)
    
    # # 设置刻度
    # locator = mdates.SecondLocator(interval = 125)  # 每隔60秒一个主刻度
    # ax.xaxis.set_major_locator(locator)
    # ax.xaxis.set_minor_locator(AutoMinorLocator(2))  # 次刻度
    
    ax.yaxis.set_major_locator(MultipleLocator(50))  # 每间隔30 MHz一个主刻度
    ax.yaxis.set_minor_locator(AutoMinorLocator(2))  # 次刻度
    
    
    # 去掉背景轴线（边框和刻度线）
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['bottom'].set_visible(False)
    ax.spines['left'].set_visible(False)
    
        
    # ax.tick_params(axis='both', which='both', labelleft=labelleft, labelbottom=labelbottom)
    ax.tick_params(axis='x', which='both', labelbottom=labelbottom, bottom=bottom, pad=2)
    ax.tick_params(axis='y', which='both', labelleft=labelleft, left=left)
    
    ax.tick_params( which='minor', length=2.5 )
    ax.tick_params( which='major', length=5, width = 2 )
    ax.set_yscale("log")
    # ax3.text(0.95, 0.05, "Australia-ASSA" ,
    #         transform=ax3.transAxes, fontsize=10, c="w", ha="right", va="bottom")
    
    ax.yaxis.set_major_locator(MultipleLocator(40))
    ax.yaxis.set_major_formatter(ScalarFormatter())
    ax.yaxis.set_minor_locator(MultipleLocator(10))    
    ax.yaxis.set_minor_formatter(NullFormatter())    
    
    plt.xlim(date2num(datetime.strptime(t11, "%H:%M:%S")), date2num(datetime.strptime(t22, "%H:%M:%S")))
    plt.ylim(f11, f22)

    return ax

if __name__ == "__main__":
    
    f11 = 55 
    f22 = 200
    
    t1_str = "03:42:00"
    t2_str = "03:45:13" 
    
    t11_str = "03:45:15"   # "03:45:13"  
    t22_str = "03:47:15"
    
    
    # 计算时间差并设置图像宽度
    t1_ax1 = datetime.strptime(t1_str, "%H:%M:%S")
    t2_ax1 = datetime.strptime(t2_str, "%H:%M:%S")
    t1_ax2 = datetime.strptime(t11_str, "%H:%M:%S")
    t2_ax2 = datetime.strptime(t22_str, "%H:%M:%S")
    
    time_diff_ax1 = (t2_ax1 - t1_ax1).total_seconds()
    time_diff_ax2 = (t2_ax2 - t1_ax2).total_seconds()
    
    total_time_diff = time_diff_ax1 + time_diff_ax2
    w_ax1 = (time_diff_ax1 / total_time_diff) * 126
    w_ax2 = (time_diff_ax2 / total_time_diff) * 126
    
    x0, y0 = 180, 74.3
    fig = plt.figure(figsize=(x0 / 25.4, y0 / 25.4), dpi=200)
    
    file1 = 'D:/event/统计数据/各事件具体信息/2024.8.23/data/SSRT_20240823_033013_59.fit.gz'
    ax1 = e_Callisto_map(fig, x0, y0, 33, 20, w_ax1, 40, file1, -1, 10.5, t1_str, t2_str, 53, 200, labelbottom=True, bottom=True, labelleft=True, left=True)   
    locator = mdates.SecondLocator(interval = 65)  # 每隔60秒一个主刻度
    ax1.xaxis.set_major_locator(locator)
    ax1.xaxis.set_minor_locator(AutoMinorLocator(2))  # 次刻度
    
    
    file2 = 'D:/event/统计数据/各事件具体信息/2024.8.23/data/SSRT_20240823_034514_59.fit.gz'
    ax2 = e_Callisto_map(fig, x0, y0, 33+w_ax1, 20, w_ax2, 40, file2, -1, 10.5, t11_str, t22_str, 53, 200, labelbottom=True, bottom=True, labelleft=False, left=False)
    locator = mdates.SecondLocator(interval = 60)  # 每隔60秒一个主刻度
    ax2.xaxis.set_major_locator(locator)
    ax2.xaxis.set_minor_locator(AutoMinorLocator(2))  # 次刻度
    
    ax2.text(0.95, 0.05, "SSRT" ,
            transform=ax2.transAxes, fontsize=10, c="w", ha="right", va="bottom")
    
    # ax4.text(x=0.05, y=0.5, s="Frequency [MHz]", va='center', ha='left', transform=ax4.transAxes, rotation=90, fontsize=10)
    
    fig.text(0.1, 0.5, 'Frequency [MHz]', ha='right', va='center', fontsize=14.5, rotation=90)
    fig.text(0.5, 0.09, 'Time on 2024-08-23[UT]', ha='center', va='bottom', fontsize=14.5)
    
    plt.show()

    fig.savefig('D:/event/统计数据/各事件具体信息/2024.8.23/spectrum_SSRT.png',dpi=400)
