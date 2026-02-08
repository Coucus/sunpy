import pandas as pd
import numpy as np
from scipy.stats import linregress
import matplotlib.pyplot as plt

df = pd.read_csv('/Users/duan/Desktop/数据/CME-height/2022-4-2.txt',
                 delim_whitespace=True)

# 基准时间
base = pd.Timestamp('2022-04-02 12:00:00')
df['datetime'] = pd.to_datetime(df['DATE'] + ' ' + df['TIME'])
df['t_sec'] = (df['datetime'] - base).dt.total_seconds()   # 秒偏移
x = df['t_sec'].values
y = df['HEIGHT'].values
slope, intercept, r_value, p_value, std_err = linregress(x, y)
releasetime=pd.Timestamp('2022-04-02 13:26:00')
releasetime=(releasetime-base).total_seconds()
print(f'斜率（速度）: {slope:.4f}  Rs/s')
print(f'截距        : {intercept:.4f}  Rs')
print(f'R²          : {r_value**2:.4f}')
print(f'斜率误差    : {std_err:.4f}')
plt.scatter(x, y, label='CME', color='tab:blue')
print(f'释放高度:{slope*releasetime+intercept:.3f} Rs')
plt.plot(x, slope * x + intercept, color='red',
         label=f'fit  y = {slope:.3f}x + {intercept:.3f}')
plt.xlabel('Time after flare (s)')
plt.ylabel('Height (Rs)')
plt.title('2013-04-11 CME-height')
plt.legend()
plt.grid(alpha=0.3)
plt.show()

