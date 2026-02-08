import cdflib
import numpy as np
from astropy.time import Time
from matplotlib.dates import DateFormatter
import matplotlib.pyplot as plt

file = r'/Users/duan/Desktop/stereo_level2_swaves_20240608_v02.cdf'
cdf1 = cdflib.CDF(file)

variable = 'avg_intens_ahead'
data = cdf1.varget(variable)          # (1440, 367)
epoch = cdf1.varget('Epoch')          # (1440, 367)

# 1) 展平并转换为秒（EPOCH16 为微秒，需除以 1e6）
epoch_flat = epoch.ravel().astype('float64')
# 若是 EPOCH16（微秒级），转换为秒；若是 CDF_EPOCH（毫秒级），改为除以 1e3
if epoch_flat.max() > 1e12:            # 经验阈值，判断为 EPOCH16
    epoch_sec = epoch_flat / 1e6
else:
    epoch_sec = epoch_flat / 1e3

# 2) 用 Astropy 构造 Time（单位秒），再转 datetime
t = Time(epoch_sec, format='unix')      # 得到 Time 对象（长度 N）
dt = t.datetime                         # Python datetime 数组（长度 N）

# 3) reshape 回原形状，并取第0频道时间轴
dt = dt.reshape(epoch.shape)           # (1440, 367)
time_for_axis = dt[:, 0]                # (1440,)

# 4) 频率与绘图（同上）
freq = cdf1.varget('frequency')
f0, f1 = freq[0] / 1e3, freq[-1] / 1e3

fig, ax = plt.subplots(figsize=(14, 4))
extent = [time_for_axis[0], time_for_axis[-1], f0, f1]
im = ax.imshow(
    data.T, aspect='auto', origin='lower',
    extent=extent, cmap='jet'
)

ax.xaxis.set_major_formatter(DateFormatter('%H:%M:%S'))
plt.xticks(rotation=0, ha='center')
ax.set_xlabel('Time (UT)')
ax.set_ylabel('Frequency (kHz)')
plt.colorbar(im, ax=ax, pad=0.02)
plt.tight_layout()
plt.show()