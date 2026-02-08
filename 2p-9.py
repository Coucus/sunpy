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


# 创建新的色标
custom_blues = LinearSegmentedColormap.from_list('CustomBlues', new_colors)
file_path = '/Users/duan/Desktop/数据/Single.xlsx'
data = pd.read_excel(file_path, sheet_name='Sheet2')
s1  = data['II-s']
e1  = data['II-e']
power1 = data['Spectral']

# 2. 读 Multiple 数据 ---------------------------------------------------------
file_path2 = '/Users/duan/Desktop/数据/Multiple.xlsx'
data2 = pd.read_excel(file_path2, sheet_name='Sheet2')
s2  = data2['II-s']
e2  = data2['II-e']
power2 = data2['Spectral']

file_path3 = '/Users/duan/Desktop/数据/Outside.xlsx'
data3 = pd.read_excel(file_path3, sheet_name='Sheet2')
s3  = data3['II-s']
e3  = data3['II-e']
power3 = data3['Spectral']

# 3. 画图 ---------------------------------------------------------------------
plt.figure(figsize=(6, 6))

# 3.1 Single：实心圆点
sc1 = plt.scatter(s1,power1,color='black',
                  s=200, marker='x', linewidth=1)

# 3.2 Multiple：空心叉号（仍用同一色标，但 facecolor='none'）
sc2 = plt.scatter(s2,power2,color='grey',
                  s=200, marker='x', linewidth=1)
sc3=plt.scatter(s3,power3,color='red',
                  s=200, marker='x', linewidth=1)
all_s = pd.concat([s1, s2, s3])
all_power = pd.concat([power1, power2, power3])
corr, p = pearsonr(all_s, all_power)
print(corr, p)
# 4. 美化 ----------------------------------------------------------------------
plt.xlabel('II-s')
plt.ylabel('Spectra')
plt.xscale('log')
plt.title('Scatter Plot with Power Color-mapping')
plt.legend()
plt.tight_layout()
plt.show()