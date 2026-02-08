import matplotlib.pyplot as plt
import pandas as pd
import matplotlib as mpl
cmap = mpl.cm.get_cmap("viridis", 10)
smap = mpl.cm.get_cmap("spring",10)
amap=mpl.cm.get_cmap("RdBu",10)
tmap=mpl.cm.get_cmap("terrain",10)
file = '/Users/duan/Desktop/数据/HCSEPDB.xlsx'
df = pd.read_excel(file, sheet_name=0)  # 读第一个 sheet
df_nosep=df.iloc[0:131]
mask_no = df['SF'] == 'no'
mask_yes = df['SF'] != 'no'
df_sep=df.iloc[132:178]
fig=plt.figure(figsize=(10,8))
ax1=fig.add_subplot(111)

'''mask_single=df['ARtype']==1
mask_multiple=df['ARtype']==2
mask_outside=df['ARtype']==3'''
'''bin_width = (df_nosep['Drift'].max() - df_nosep['Drift'].min()) / num_bins
bins0 = np.arange(df_nosep['Drift'].min(), df_nosep['Drift'].max() + bin_width, bin_width)
hist, bin_edges = np.histogram(df_sep[mask_yes]['Drift'], bins=bins0)
hist1, bin_edges1 = np.histogram(df_nosep[mask_yes]['Drift'], bins=bins0)
ax2.bar(bin_edges[:-1], 100*hist/(hist+hist1), width=bin_width, label='with sep',color=cmap(1),facecolor='none',edgecolor=cmap(1))
ax2.bar(bin_edges1[:-1], -100*hist1/(hist+hist1), width=bin_width, label='without sep',color=cmap(5),facecolor='none',edgecolor=cmap(5))
ax1.set_ylim(-100, 100)
ax2.set_ylim(-100, 100)'''
ax1.scatter(df_nosep[mask_yes]['Vcme(km/s)'],df_nosep[mask_yes]['EF'],color=cmap(5),facecolor='none',s=80)
ax1.scatter(df_sep[mask_yes]['Vcme(km/s)'],df_sep[mask_yes]['EF'], color=cmap(1),facecolor='none',s=80)
ax1.set_yscale('log')
ax1.set_xscale('log')

ax1.set_ylim(0.01,200)


ax1.set_xlim(500,3000)
ax1.set_ylabel('End Freqency(Mhz)')
ax1.set_xlabel('Vcme(km/s)')

plt.show()