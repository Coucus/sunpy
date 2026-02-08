import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import matplotlib as mpl
cmap = mpl.cm.get_cmap("viridis", 10)
smap = mpl.cm.get_cmap("spring",10)
amap=mpl.cm.get_cmap("RdBu",10)
tmap=mpl.cm.get_cmap("terrain",10)
file = '/Users/duan/Desktop/数据/HCSEPDB.xlsx'
df = pd.read_excel(file, sheet_name=0)  # 读第一个 sheet
mask_rhight=df['VDA'] != 'no'
fig=plt.figure(figsize=(6,6))
df = df[pd.to_numeric(df['R-height'], errors='coerce').notna()]

# ---- 3. 拆分正/负 ----
pos_mask = df['After/before'] > 0
neg_mask = df['After/before'] < 0

# ---- 4. 画图 ----
fig = plt.figure(figsize=(6, 6))
ax1 = fig.add_subplot(111)

# 正数用圆圈
ax1.scatter(df[pos_mask]['After/before'],
            df[pos_mask]['R-height'],
            s=100, marker='o', label='After > 0',facecolor='none',edgecolors='tab:blue')

# 负数用三角
ax1.scatter(df[neg_mask]['After/before'],
            df[neg_mask]['R-height'],
            s=100, marker='^', label='Before < 0', facecolor='none',edgecolors='tab:red')

# 辅助线
ax1.plot(0 * np.arange(0, 20, 0.1), np.arange(0, 20, 0.1),
         linestyle='--', color='black')
ax1.set_yscale('log')
ax1.set_ylim(0,20)
ax1.set_xlabel('t_release-tDH-II',fontsize=12)
ax1.set_ylabel('CME-height',fontsize=12)
files = {
    'Single':   '/Users/duan/Desktop/数据/Single.xlsx',
    'Outside':  '/Users/duan/Desktop/数据/Outside.xlsx',
    'Multiple': '/Users/duan/Desktop/数据/Multiple.xlsx'
}

# 2. 建图（只建一次）
plt.figure(figsize=(6, 6))

for label, path in files.items():
    df = pd.read_excel(path)
    # 把 R-height 列里的非数字变成 NaN 并丢掉
    df = df[pd.to_numeric(df['R-height'], errors='coerce').notna()]
    plt.scatter(df['Spectral'], df['R-height'],
                alpha=0.7, s=40,color='black')

# 3. 图例与标签
plt.xlabel('Spectral')
plt.ylabel('R-height')

plt.yscale('log')
plt.show()