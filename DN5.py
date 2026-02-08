import matplotlib.colors
import matplotlib.pyplot as plt
from matplotlib.patches import ConnectionPatch
import astropy.units as u
from astropy.coordinates import SkyCoord
from matplotlib.colors import LogNorm
import sunpy.map
import matplotlib.patches as patches
import numpy as np
from sunpy.map import Map
import matplotlib.colors as mcolors
import matplotlib as mpl
from scipy import signal
from waveletFunctions import wavelet, wave_signif
from matplotlib.colors import LinearSegmentedColormap
import scipy.io as spio
cmap = mpl.cm.get_cmap("viridis", 10)
smap = mpl.cm.get_cmap("spring", 10)
amap = mpl.cm.get_cmap("cool", 15)
tmap = mpl.cm.get_cmap("winter", 10)
rmap = mpl.cm.get_cmap("Reds", 10)
rmap1 = mpl.cm.get_cmap("RdPu", 10)
gmap = mpl.cm.get_cmap("Greens", 10)
arcsecs = u.def_unit('arcsecs', u.arcsec)
# 启用自定义单位
u.add_enabled_units([arcsecs])
aia_304 = sunpy.map.Map('/Users/duan/Desktop/数据/liting_figure/sfig2/aia.lev1_euv_12s.2024-08-25T094807Z.304.image_lev1.fits')
aia_304_2=  sunpy.map.Map('/Users/duan/Desktop/数据/liting_figure/sfig2/aia.lev1_euv_12s.2024-08-25T095131Z.304.image_lev1.fits')
aia_131_2 = sunpy.map.Map('/Users/duan/Desktop/数据/liting_figure/sfig2/aia.lev1_euv_12s.2024-08-25T095132Z.131.image_lev1.fits')
aia_131 = sunpy.map.Map('/Users/duan/Desktop/数据/liting_figure/sfig2/aia.lev1_euv_12s.2024-08-25T094808Z.131.image_lev1.fits')
hmi =  sunpy.map.Map('/Users/duan/Desktop/数据/liting_figure/sfig2/hmi.M_45s.20240825_094800_TAI.2.magnetogram.fits')
hmi = hmi.rotate(method='scipy')
data1=spio.readsav('/Users/duan/Desktop/数据/liting_figure/sfig2/arc_line1.sav')
data2=spio.readsav('/Users/duan/Desktop/数据/liting_figure/sfig2/ribbion304.sav')
data3=spio.readsav('/Users/duan/Desktop/数据/liting_figure/sfig2/ribbion131.sav')
fig = plt.figure(figsize=(22, 19))

bottom_left = [240, -230] * u.arcsec
top_right = [390, -80] * u.arcsec
aia_304_smap = aia_304.submap(SkyCoord(*bottom_left, frame=aia_304.coordinate_frame),
                               top_right=SkyCoord(*top_right, frame=aia_304.coordinate_frame))
aia_304_smap_2 =  aia_304_2.submap(SkyCoord(*bottom_left, frame=aia_304_2.coordinate_frame),
                               top_right=SkyCoord(*top_right, frame=aia_304_2.coordinate_frame))
ax1 = fig.add_axes([0.08, 0.53, 0.4, 0.4],  projection=aia_304_smap)
aia_304_smap.plot(axes=ax1,norm=LogNorm(vmin=10, vmax=1000),cmap='sdoaia304')
ax1.grid(False)
ax1.tick_params(labelsize=18)
ax1.set_title(' ')
ax1.text(0.05 ,0.93, r'$AIA\ 304\ \AA$ 09:48:07 UT',transform=ax1.transAxes,color='white',fontsize=24)
lon, lat = ax1.coords[0], ax1.coords[1]
lon.frame.set_linewidth(1)
lat.frame.set_linewidth(1)
lon.set_axislabel(' ',fontsize=20)
lat.set_axislabel('Solar Y',fontsize=28)
ax2 =  fig.add_axes([0.5, 0.53, 0.4, 0.4],  projection=aia_304_smap_2)
aia_304_smap_2.plot(axes=ax2,norm=LogNorm(vmin=10, vmax=1000),cmap='sdoaia304')
ax2.text(0.05 ,0.93, r'$AIA\ 304\ \AA$ 09:51:29 UT',transform=ax2.transAxes,color='white',fontsize=24)
lon, lat = ax2.coords[0], ax2.coords[1]
lon.frame.set_linewidth(1)
lat.frame.set_linewidth(1)
lon.set_axislabel(' ',fontsize=20)
lat.set_axislabel(' ',fontsize=20)
ax2.tick_params(labelsize=18)
ax2.set_title(' ')
ax2.grid(False)


aia_131_smap = aia_131.submap(SkyCoord(*bottom_left, frame=aia_131.coordinate_frame),
                               top_right=SkyCoord(*top_right, frame=aia_131.coordinate_frame))
ax3 = fig.add_axes([0.08, 0.07, 0.4, 0.4],  projection=aia_131_smap)
aia_131_smap.plot(axes=ax3,norm=LogNorm(vmin=10, vmax=1000),cmap='sdoaia131')
ax3.grid(False)
ax3.tick_params(labelsize=18)
ax3.set_title(' ')
ax3.text(0.05 ,0.93, r'$AIA\ 131\ \AA$ 09:48:07 UT',transform=ax3.transAxes,color='white',fontsize=24)
lon, lat = ax3.coords[0], ax3.coords[1]
lon.frame.set_linewidth(1)
lat.frame.set_linewidth(1)
lon.set_axislabel('Solar X',fontsize=28)
lat.set_axislabel('Solar Y',fontsize=28)
#ax3.plot(data1['xx'],data1['yy'],color=smap(6),linewidth=5,linestyle='--',alpha=1)
ax3.text(0.2 ,0.44, r'$ER$',transform=ax3.transAxes,color=smap(6),fontsize=30,alpha=1)
ax3.text(0.7 ,0.41, r'$WR$',transform=ax3.transAxes,color=smap(6),fontsize=30,alpha=1)

ax1.text(0.2 ,0.44, r'$ER$',transform=ax1.transAxes,color=smap(6),fontsize=30,alpha=1)
ax1.text(0.7 ,0.41, r'$WR$',transform=ax1.transAxes,color=smap(6),fontsize=30,alpha=1)


aia_131_smap_2 = aia_131_2.submap(SkyCoord(*bottom_left, frame=aia_131.coordinate_frame),
                               top_right=SkyCoord(*top_right, frame=aia_131.coordinate_frame))
ax4 = fig.add_axes([0.5, 0.07, 0.4, 0.4],  projection=aia_131_smap_2)
aia_131_smap_2.plot(axes=ax4,norm=LogNorm(vmin=10, vmax=1000),cmap='sdoaia131')
ax4.grid(False)
ax4.tick_params(labelsize=18)
ax4.set_title(' ')
ax4.text(0.56 ,0.65, r'$Flare\ loops$',transform=ax4.transAxes,color=smap(6),fontsize=30)
ax4.annotate(' ', xy=(150, 120), xytext=(180, 160),color=smap(6),fontsize=20,
            arrowprops=dict(facecolor=smap(6), edgecolor=smap(6),
                             linewidth=1.5,alpha=1))
ax4.text(0.05 ,0.93, r'$AIA\ 131\ \AA$ 09:51:32 UT',transform=ax4.transAxes,color='white',fontsize=24)
lon, lat = ax4.coords[0], ax4.coords[1]
lon.frame.set_linewidth(1)
lat.frame.set_linewidth(1)
lon.set_axislabel('Solar X',fontsize=28)
lat.set_axislabel(' ',fontsize=20)

'''ax5 = fig.add_axes([0.69, 0.62, 0.3, 0.3])
ax5.imshow(np.log10(data2['slice'][:,20:60]),vmin=1.1,vmax=3,cmap='sdoaia304')
ax5.set_aspect(0.5)
ax5.invert_yaxis()
ax5.set_ylabel('Slice C-D (Mm)',fontsize=24)
ax5.set_xticks([4,29])
ax5.set_xticklabels(['09:45:00','09:50:00'],fontsize=20)
ax5.set_yticks([0,25,50])
ax5.set_yticklabels(['0','10','20'],fontsize=20)

ax6 = fig.add_axes([0.69, 0.25, 0.3, 0.3])
ax6.imshow(np.log10(data3['slice'][:,20:60]),vmin=1.1,vmax=3,cmap='sdoaia131')
ax6.set_aspect(0.5)
ax6.invert_yaxis()
ax6.set_ylabel('Slice C-D (Mm)',fontsize=24)
ax6.set_xticks([4,29])
ax6.set_xticklabels(['09:45:00','09:50:00'],fontsize=20)
ax6.set_xlabel('Time (UT since 2024/08/25 09:44:08 UT)',fontsize=25)
ax6.set_yticks([0,25,50])
ax6.set_yticklabels(['0','10','20'],fontsize=20)'''



ax1.text(0.0 ,1.02, r'$A1$',transform=ax1.transAxes,color='black',fontsize=35)
ax2.text(0.0 ,1.02, r'$A2$',transform=ax2.transAxes,color='black',fontsize=35)
ax3.text(0.0 ,1.02, r'$B1$',transform=ax3.transAxes,color='black',fontsize=35)
ax4.text(0.0 ,1.02, r'$B2$',transform=ax4.transAxes,color='black',fontsize=35)



hmi_smap = hmi.submap(SkyCoord(*bottom_left, frame=hmi.coordinate_frame),
                      top_right=SkyCoord(*top_right, frame=hmi.coordinate_frame))

'''ax5.text(0.0 ,1.04, r'$a3$',transform=ax5.transAxes,color='black',fontsize=30)
ax6.text(0.0 ,1.04, r'$b3$',transform=ax6.transAxes,color='black',fontsize=30)

ax5.plot(np.linspace(15,20),np.linspace(13,20),color='black',linewidth=3,linestyle='--')
ax5.plot(np.linspace(18,21),np.linspace(6,18),color='black',linewidth=3,linestyle='--')
ax5.text(1 ,15, r'$50-150\ km\ s^{-1}$',color='black',fontsize=24)

ax6.plot(np.linspace(15,20),np.linspace(13,20),color='black',linewidth=3,linestyle='--')
ax6.plot(np.linspace(17,20),np.linspace(3,14),color='black',linewidth=3,linestyle='--')
ax6.text(1 ,15, r'$50-130\ km\ s^{-1}$',color='black',fontsize=24)

ax5.text(0.05 ,0.93, r'$AIA\ 304\ \AA$',transform=ax5.transAxes,color='white',fontsize=24)
ax6.text(0.05 ,0.93, r'$AIA\ 131\ \AA$',transform=ax6.transAxes,color='white',fontsize=24)'''


ax3.set_yticklabels([])
ax4.set_yticklabels([])
ax1.tick_params(axis='both', which='major', labelsize=25)
ax2.tick_params(axis='both', which='major', labelsize=25)
ax3.tick_params(axis='both', labelsize=25)
ax4.tick_params(axis='both', labelsize=25)

ax1.tick_params(axis='both', which='major', length=5,width=2)
ax2.tick_params(axis='both', which='major', length=5,width=2)
ax3.tick_params(axis='both', which='major', length=5,width=2)
ax4.tick_params(axis='both', which='major', length=5,width=2)




plt.show()

