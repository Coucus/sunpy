import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl
import matplotlib.cm as cm
from matplotlib.colors import LinearSegmentedColormap
from scipy.stats import pearsonr
blues = cm.get_cmap('Blues', 256)

# 只取后一半（128~255），即去掉浅色部分
new_colors = blues(np.linspace(0.2, 0.9, 200))

cmap = mpl.colormaps["viridis"].resampled(10)
# 创建新的色标
custom_blues = LinearSegmentedColormap.from_list('CustomBlues', new_colors)
file_path = '/Users/duan/Desktop/数据/Single.xlsx'
data = pd.read_excel(file_path, sheet_name='Sheet1')
p1 = data['Spectral']

# 2. 读 Multiple 数据 ---------------------------------------------------------
file_path2 = '/Users/duan/Desktop/数据/Multiple.xlsx'
data2 = pd.read_excel(file_path2, sheet_name='Sheet1')

p2 = data2['Spectral']

file_path3 = '/Users/duan/Desktop/数据/Outside.xlsx'
data3 = pd.read_excel(file_path3, sheet_name='Sheet1')

p3 = data3['Spectral']

file_path = '/Users/duan/Desktop/数据/Single.xlsx'
data = pd.read_excel(file_path, sheet_name='Sheet2')
e1 = data['Spectral']

# 2. 读 Multiple 数据 ---------------------------------------------------------
file_path2 = '/Users/duan/Desktop/数据/Multiple.xlsx'
data2 = pd.read_excel(file_path2, sheet_name='Sheet2')

e2 = data2['Spectral']

file_path3 = '/Users/duan/Desktop/数据/Outside.xlsx'
data3 = pd.read_excel(file_path3, sheet_name='Sheet2')

e3 = data3['Spectral']
# 3. 画图 ---------------------------------------------------------------------
plt.figure(figsize=(8, 8), dpi=200)

all_p = pd.concat([p1, p2, p3])
all_e = pd.concat([e1, e2, e3])
corr, p = pearsonr(all_p, all_e)

sc1 = plt.scatter(p1, e1, facecolor='none', ec=cmap(1), s=600, marker='o', linewidth=3)
sc2 = plt.scatter(p2, e2, ec=cmap(1), s=600, marker='o', linewidth=3, facecolor='none')
sc3 = plt.scatter(p3, e3, ec=cmap(1), s=600, marker='o', linewidth=3, facecolor='none')

# ✅ 修复 text 不显示的问题
ax = plt.gca()
ax.text(0.75, 0.05, f'r: {corr:.3f}',
        transform=ax.transAxes,
        fontsize=20,fontweight='bold')
ax.text(0.75, 0.13, f'p: {p:.3f}',transform=ax.transAxes, fontsize=20,fontweight='bold')
ax.text(0.75, 0.21, 'N=36',transform=ax.transAxes, fontsize=20,fontweight='bold')
ax.tick_params(labelsize=18)
print(len(all_p))# x轴刻度
plt.xlabel('Proton-power', fontsize=20)
plt.ylabel('Electron-power', fontsize=20)
plt.grid(True, alpha=0.9)
plt.tight_layout()
plt.show()