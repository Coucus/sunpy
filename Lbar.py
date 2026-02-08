import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl
import pandas as pd

cmap = mpl.colormaps["viridis"].resampled(10)
smap = mpl.colormaps["spring"].resampled(10)
df = pd.read_excel('/Users/duan/Desktop/Ribbondynamics段.xlsx')
num_bins=6
bin_width = (25 - 10) / num_bins
bins0 = np.arange(10, 25+ bin_width, bin_width)
hist, bin_edges = np.histogram(df['period-use'], bins=bins0)
fig,ax=plt.subplots(figsize=(8, 8),dpi=100)
ax.bar(bin_edges[:-1],hist, width=bin_width, align='edge',color='k',alpha=1, facecolor='none', edgecolor='k',linewidth=2)
ax.set_ylim([0,10])
ax.set_xlabel('Period (sec)',fontsize=20)
ax.set_ylabel('Numbers',fontsize=20)
ax.tick_params(axis='both', which='major', length=5,width=2,labelsize=20)
ax.grid(axis='y',alpha=0.5)
ax.text(0.6,0.9,r'$\mathbf{N_{total}=31}$' ,transform=ax.transAxes,fontsize=29)
plt.show()