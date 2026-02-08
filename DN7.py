import matplotlib.colors
import matplotlib.pyplot as plt
from matplotlib.patches import ConnectionPatch
import astropy.units as u
from astropy.coordinates import SkyCoord
import sunpy.map
import matplotlib.patches as patches
import numpy as np
from sunpy.map import Map
import matplotlib as mpl
from scipy import signal
from waveletFunctions import wavelet, wave_signif
from matplotlib.colors import LinearSegmentedColormap
import scipy.io as spio
cmap = mpl.cm.get_cmap("viridis", 10)
smap = mpl.cm.get_cmap("spring", 10)
amap = mpl.cm.get_cmap("cool", 15)
tmap = mpl.cm.get_cmap("winter", 10)
pmap = mpl.cm.get_cmap("Purples", 10)
ppmap = mpl.cm.get_cmap("RdPu", 10)
arcsecs = u.def_unit('arcsecs', u.arcsec)
# 启用自定义单位
u.add_enabled_units([arcsecs])
Iris1330 = spio.readsav('/Users/duan/Desktop/数据/liting_figure/sfig4/maps_1330.sav')
fig = plt.figure(figsize=(21, 17),dpi=200)
ax1 = fig.add_axes([0.1, 0.68, 0.35, 0.29])
ax2 = fig.add_axes([0.1, 0.38, 0.35, 0.29])
ax3 = fig.add_axes([0.1, 0.08, 0.35, 0.29])
ax4 = fig.add_axes([0.5, 0.68, 0.35, 0.29])
ax5 = fig.add_axes([0.5, 0.38, 0.35, 0.29])
ax6 = fig.add_axes([0.5, 0.08, 0.35, 0.29])
ax1.imshow(np.log10(Iris1330['map_1330'][4]),vmin=0,vmax=2.5,cmap='euvi195')
ax2.imshow(np.log10(Iris1330['map_1330'][5]),vmin=0,vmax=2.5,cmap='euvi195')
ax3.imshow(np.log10(Iris1330['map_1330'][6]),vmin=0,vmax=2.5,cmap='euvi195')
ax4.imshow(np.log10(Iris1330['map_1330'][7]),vmin=0,vmax=3,cmap='euvi195')
ax5.imshow(np.log10(Iris1330['map_1330'][8]),vmin=0,vmax=3,cmap='euvi195')
ax6.imshow(np.log10(Iris1330['map_1330'][9]),vmin=0,vmax=3,cmap='euvi195')
ax1.invert_yaxis()
ax2.invert_yaxis()
ax3.invert_yaxis()
ax4.invert_yaxis()
ax5.invert_yaxis()
ax6.invert_yaxis()
ax1.set_xticks([0,15,30,45])
ax1.set_xticklabels(['285"','290"','295"','300"'],fontsize=20)
ax1.set_yticks([5,20])
ax1.set_yticklabels(['-170"','-165"'],fontsize=20)
ax1.set_ylabel('Solar Y',fontsize=25)
ax1.set_xlabel(' ',fontsize=25)

ax2.set_xticks([0,15,30,45])
ax2.set_xticklabels(['285"','290"','295"','300"'],fontsize=20)
ax2.set_yticks([5,20])
ax2.set_yticklabels(['-170"','-165"'],fontsize=20)
ax2.set_ylabel('Solar Y',fontsize=25)
ax2.set_xlabel(' ',fontsize=25)

ax3.set_xticks([0,15,30,45])
ax3.set_xticklabels(['285"','290"','295"','300"'],fontsize=20)
ax3.set_yticks([5,20])
ax3.set_yticklabels(['-170"','-165"'],fontsize=20)
ax3.set_ylabel('Solar Y',fontsize=25)
ax3.set_xlabel('Solar X',fontsize=25)


ax4.set_xticks([0,15,30,45])
ax4.set_xticklabels(['285"','290"','295"','300"'],fontsize=20)
ax4.set_yticks([5,20])
ax4.set_yticklabels(['-170"','-165"'],fontsize=20)
ax4.set_ylabel(' ',fontsize=25)
ax4.set_xlabel(' ',fontsize=25)

ax5.set_xticks([0,15,30,45])
ax5.set_xticklabels(['285"','290"','295"','300"'],fontsize=20)
ax5.set_yticks([5,20])
ax5.set_yticklabels(['-170"','-165"'],fontsize=20)
ax5.set_ylabel(' ',fontsize=25)
ax5.set_xlabel(' ',fontsize=25)


ax6.set_xticks([0,15,30,45])
ax6.set_xticklabels(['285"','290"','295"','300"'],fontsize=20)
ax6.set_yticks([5,20])
ax6.set_yticklabels(['-170"','-165"'],fontsize=20)
ax6.set_ylabel(' ',fontsize=25)
ax6.set_xlabel('Solar X',fontsize=25)

ax1.text(0.0 ,1.04, r'$A1$',transform=ax1.transAxes,color='black',fontsize=35)
ax2.text(0.0 ,1.04, r'$A2$',transform=ax2.transAxes,color='black',fontsize=35)
ax3.text(0.0 ,1.04, r'$A3$',transform=ax3.transAxes,color='black',fontsize=35)
ax4.text(0.0 ,1.04, r'$B1$',transform=ax4.transAxes,color='black',fontsize=35)
ax5.text(0.0 ,1.04, r'$B2$',transform=ax5.transAxes,color='black',fontsize=35)
ax6.text(0.0 ,1.04, r'$B3$',transform=ax6.transAxes,color='black',fontsize=35)


ax1.text(0.05 ,0.9, r'$09:47:55.565\ UT$',transform=ax1.transAxes,color='white',fontsize=20)
ax2.text(0.05 ,0.9, r'$09:47:56.402\ UT$',transform=ax2.transAxes,color='white',fontsize=20)
ax3.text(0.05 ,0.9, r'$09:47:57.292\ UT$',transform=ax3.transAxes,color='white',fontsize=20)
ax4.text(0.05 ,0.9, r'$09:48:04.996\ UT$',transform=ax4.transAxes,color='white',fontsize=20)
ax5.text(0.05 ,0.9, r'$09:48:06.737\ UT$',transform=ax5.transAxes,color='white',fontsize=20)
ax6.text(0.05 ,0.9, r'$09:48:07.604\ UT$',transform=ax6.transAxes,color='white',fontsize=20)





ax1.plot([29, 29], [24, 16], linestyle='-', color=amap(3), linewidth=6,alpha=1)
ax1.annotate('', xy=(29, 16), xytext=(29, 17),
            arrowprops=dict(facecolor=amap(3), edgecolor=amap(3),
                             linewidth=4,alpha=1))
ax2.plot([24, 24], [23, 15], linestyle='-', color=amap(3), linewidth=6,alpha=1)
ax2.annotate('', xy=(24, 15), xytext=(24, 16),
            arrowprops=dict(facecolor=amap(3), edgecolor=amap(3),
                            linewidth=4,alpha=1))
ax3.annotate('', xy=(13, 12), xytext=(13, 13),
            arrowprops=dict(facecolor=amap(3), edgecolor=amap(3),
                             linewidth=4,alpha=1))
ax3.plot([13, 13], [20, 13], linestyle='-', color=amap(3), linewidth=6,alpha=1)

ax3.plot([29, 29], [24, 16], linestyle='--', color=amap(3), linewidth=6,alpha=0.8)
ax3.annotate('', xy=(29, 16), xytext=(29, 17),
            arrowprops=dict(facecolor=amap(3), edgecolor=amap(3),
                             linewidth=4,alpha=0.8))
ax3.plot([24, 24], [23, 15], linestyle='--', color=amap(3), linewidth=6,alpha=0.8)
ax3.annotate('', xy=(24, 15), xytext=(24, 16),
            arrowprops=dict(facecolor=amap(3), edgecolor=amap(3),
                            linewidth=4,alpha=0.8))



ax4.plot([23, 23], [23, 15], linestyle='-', color=amap(3), linewidth=6,alpha=1)
ax4.annotate('', xy=(23, 15), xytext=(23, 16),
            arrowprops=dict(facecolor=amap(3), edgecolor=amap(3),
                             linewidth=4,alpha=1))
ax5.plot([27, 27], [23, 15], linestyle='-', color=amap(3), linewidth=6,alpha=1)
ax5.annotate('', xy=(27, 15), xytext=(27, 16),
            arrowprops=dict(facecolor=amap(3), edgecolor=amap(3),
                            linewidth=4,alpha=1))
ax6.plot([35, 35], [24, 16], linestyle='-', color=amap(3), linewidth=6,alpha=1)
ax6.annotate('', xy=(35, 16), xytext=(35, 17),
            arrowprops=dict(facecolor=amap(3), edgecolor=amap(3),
                             linewidth=4,alpha=1))

ax6.plot([23, 23], [23, 15], linestyle='--', color=amap(3), linewidth=6,alpha=0.8)
ax6.annotate('', xy=(23, 15), xytext=(23, 16),
            arrowprops=dict(facecolor=amap(3), edgecolor=amap(3),
                             linewidth=4,alpha=0.8))
ax6.plot([27, 27], [23, 15], linestyle='--', color=amap(3), linewidth=6,alpha=0.8)
ax6.annotate('', xy=(27, 15), xytext=(27, 16),
            arrowprops=dict(facecolor=amap(3), edgecolor=amap(3),
                            linewidth=4,alpha=0.8))


ax1.text(0.5 ,0.85, r'$K11$',transform=ax1.transAxes,color=amap(3),fontsize=24)
ax2.text(0.4 ,0.82, r'$K12$',transform=ax2.transAxes,color=amap(3),fontsize=24)
ax3.text(0.2 ,0.75, r'$K13$',transform=ax3.transAxes,color=amap(3),fontsize=24)
ax4.text(0.38 ,0.82, r'$K14$',transform=ax4.transAxes,color=amap(3),fontsize=24)
ax5.text(0.45 ,0.82, r'$K15$',transform=ax5.transAxes,color=amap(3),fontsize=24)
ax6.text(0.6 ,0.83, r'$K16$',transform=ax6.transAxes,color=amap(3),fontsize=24)

plt.show()