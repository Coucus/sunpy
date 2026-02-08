import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl
import matplotlib.cm as cm
from matplotlib.colors import LinearSegmentedColormap

blues = cm.get_cmap('Blues', 256)

# 只取后一半（128~255），即去掉浅色部分
new_colors = blues(np.linspace(0.2, 0.9, 200))


# 创建新的色标
custom_blues = LinearSegmentedColormap.from_list('CustomBlues', new_colors)
file_path = '/Users/duan/Desktop/数据/Single.xlsx'
data = pd.read_excel(file_path, sheet_name='Sheet1')
c1 = data['CME']
f1 = data['Spectral']

# 2. 读 Multiple 数据 ---------------------------------------------------------
file_path2 = '/Users/duan/Desktop/数据/Multiple.xlsx'
data2 = pd.read_excel(file_path2, sheet_name='Sheet1')
c2 = data2['CME']
f2 = data2['Spectral']

file_path3 = '/Users/duan/Desktop/数据/Outside.xlsx'
data3 = pd.read_excel(file_path3, sheet_name='Sheet1')
c3 = data3['CME']
f3 = data3['Spectral']


# 3. 画图 ---------------------------------------------------------------------
plt.figure(figsize=(6, 6))

# 3.1 Single：实心圆点
sc1 = plt.scatter(c1, f1,facecolor='none',ec='black',
                  s=200, marker='o', linewidth=1)
sc2 = plt.scatter(c2, f2,c='black',
                  s=200, marker='x', linewidth=2)
sc3 = plt.scatter(c3, f3,c='black',
                  s=200, marker='+', linewidth=2)
plt.xscale('log')

plt.xlabel('Proton-power')
plt.ylabel('Electron-power')


plt.show()