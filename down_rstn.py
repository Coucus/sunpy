# -*- coding: utf-8 -*-
"""
Created on Fri Apr 25 13:49:40 2025

@author: DELL
"""

import solnet
import solnet.plot
from matplotlib import pyplot as plt
from scipy.stats import scoreatpercentile as percentile
import matplotlib.dates as mdates

date = '2025-01-10'
sites = solnet.check_data_availability(date)
print("可用站点：", sites)

# 下载数据（注意：返回的是列表）
filenames = solnet.download_data(date, sites='palehua', save_dir='D:/event/统计数据/各事件具体信息/20250110/data/')




















