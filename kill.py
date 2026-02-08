import matplotlib.pyplot as plt
import numpy as np
import os, glob
from scipy.io import readsav
import pickle
import matplotlib.pyplot as plt
from scipy.io import loadmat
from datetime import datetime, timedelta
from scipy.ndimage import uniform_filter
from scipy.io import readsav
import matplotlib.dates as mdates
import pytz
from time import strptime, strftime, localtime, mktime

# 指定你的 .sav 文件路径
file_path = '/Users/duan/Desktop/20240923/fig1/hxi_lightcurve_20240923_095800_v10.sav'

# 使用 readsav 函数读取文件
data = readsav(file_path, python_dict=True)

# header = readsav(file_path, header=True, python_dict=False)
## lcstr是字典，里面储存了很多值，要先提取出字典里所有的数据
## 再根据关键字提取画图所需的数据

lcstr = data['lcstr']
sptimes = lcstr['SPTIMES']
exptime = lcstr['EXPTIME']
enebins = lcstr['enebins']
datax = lcstr['data']
databkg = lcstr['databkg']
collindex = lcstr['collindex']
unit = lcstr['unit']

hxitimes = sptimes + 0.5 * exptime
lcs = lcstr['data']
channel_0_data = lcs[0][:, 0]  # 10-20,20-50,50-100,100-300
channel_1_data = lcs[0][:, 1]
channel_2_data = lcs[0][:, 2]
channel_3_data = lcs[0][:, 3]

##  因为lcs是0行0列数据，需要把它展开，展成一维数组才行
all_times = np.concatenate(hxitimes)

# # 将Unix时间戳转换为datetime对象
# date_times = [datetime.fromtimestamp(ts) for ts in all_times]
### 但是我们一般使用的是utc时区的时间，因此要将两者做好
utc_times = [datetime.utcfromtimestamp(ts).replace(tzinfo=pytz.utc) for ts in all_times]
# times = [datetime(2023, 5, 8, 8, 15, 0) + timedelta(seconds=i*1.5) for i in range(len(channel_0_data))]


# 绘制第一个通道的流量曲线图
ax = plt.figure(figsize=(10, 6)).add_subplot()
ax.plot(utc_times, channel_0_data, label='10-20 keV', color='black')  # 绘制第一个通道
'''ax.plot(utc_times, channel_1_data, label='20-50 keV', color='red')  # 绘制第一个通道
ax.plot(utc_times, channel_2_data, label='50-100 keV', color='green')  # 绘制第一个通道
ax.plot(utc_times, channel_3_data, label='100-300 keV', color='blue')  # 绘制第一个通道'''

# ax.plot(times, channel_0_data, label='Channel 0')  # 绘制第一个通道

ax.set_ylabel('Frequency (MHz)', fontsize=15)
ax.set_xlabel('Time (UT)', fontsize=15)

##设置峰值线


# # 设置x轴的格式为小时和分钟
# ax.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))

# 添加图例、标签和标题
plt.legend()
plt.xlabel('Time (s)')
plt.ylabel('Flux')
plt.title('HXI Lightcurve')

# save_dir = 'D:/event/20230508/image/hxi/flux/'
# os.makedirs(save_dir, exist_ok=True)

# plt.subplots_adjust(hspace=0.2)  # 根据需要调整hspace的值
plt.show()