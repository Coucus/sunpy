import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import astropy.units as u
from astropy.coordinates import SkyCoord
import matplotlib as mpl
import sunpy.map
from sunpy.coordinates import frames

data = np.full((11, 11), np.nan)
cmap = mpl.colormaps["viridis"].resampled(10)
# Define a reference coordinate and create a header using sunpy.map.make_fitswcs_header
skycoord = SkyCoord(0*u.arcsec, 0*u.arcsec, obstime='2013-10-28',
                    observer='earth', frame=frames.Helioprojective)

# Scale set to the following for solar limb to be in the field of view
header = sunpy.map.make_fitswcs_header(data, skycoord, scale=[220, 220]*u.arcsec/u.pixel)

# Use sunpy.map.Map to create the blank map
blank_map = sunpy.map.Map(data, header)
fig = plt.figure(figsize=(8.8,4.2),dpi=200)
ax = fig.add_axes([0.01, 0.53, 0.42, 0.42], projection=blank_map)
#ax = fig.add_subplot(projection=blank_map)
blank_map.plot(axes=ax)
blank_map.draw_limb(axes=ax, color="k")
blank_map.draw_grid(axes=ax, color="k")
df = pd.read_excel('/Users/duan/Desktop/HCSEPDB-test.xlsx')
mask_sep=df['SEP']=='Y'
mask_nosep=df['SEP']=='N'
mask_silence=df['TypeII-Cat']=='m-only'

xc=df['Lon(deg)'][mask_nosep][mask_silence]
yc=df['Lat(deg)'][mask_nosep][mask_silence]
xc_arr = xc.values * u.arcsec *5.33*2 # 单位被剥离，返回 ndarray
yc_arr = yc.values * u.arcsec *5.33*2
coords = SkyCoord(xc_arr, yc_arr, frame=blank_map.coordinate_frame)
ax.plot_coord(coords, 'o', color=cmap(5), markersize=10, markerfacecolor='none',label='Non-SEP')
xc=df['Lon(deg)'][mask_sep][mask_silence]
yc=df['Lat(deg)'][mask_sep][mask_silence]
xc_arr = xc.values * u.arcsec *5.33*2 # 单位被剥离，返回 ndarray
yc_arr = yc.values * u.arcsec *5.33*2
coords = SkyCoord(xc_arr, yc_arr, frame=blank_map.coordinate_frame)
ax.plot_coord(coords, 'o', color=cmap(1), markersize=10, markerfacecolor='none',label='SEP')
ax.set_title('m-only',fontweight='bold')
ax.set_xlabel(' ')
ax.set_ylabel(' ')
ax.text(0.6,0.93,'SEPs:{:.0f}'.format(len(df['Lon(deg)'][mask_sep][mask_silence])),transform=ax.transAxes,
        color=cmap(1),fontsize=9,fontweight='bold')
ax.text(0.42,0.03,'Non-SEPs:{:.0f}'.format(len(df['Lon(deg)'][mask_silence])-len(df['Lon(deg)'][mask_sep][mask_silence])),transform=ax.transAxes,
        color=cmap(5),fontsize=9,fontweight='bold')
ax.tick_params(axis='x',labelbottom=False)


#ax.legend(fontsize=8,loc='lower right')


ax2 = fig.add_axes([0.32, 0.53, 0.42, 0.42], projection=blank_map)
#ax = fig.add_subplot(projection=blank_map)
blank_map.plot(axes=ax2)
blank_map.draw_limb(axes=ax2, color="k")
blank_map.draw_grid(axes=ax2, color="k")

mask_dh=df['TypeII-Cat']=='DH-only'

xc=df['Lon(deg)'][mask_nosep][mask_dh]
yc=df['Lat(deg)'][mask_nosep][mask_dh]
xc_arr = xc.values * u.arcsec *5.33*2 # 单位被剥离，返回 ndarray
yc_arr = yc.values * u.arcsec *5.33*2
coords = SkyCoord(xc_arr, yc_arr, frame=blank_map.coordinate_frame)
ax2.plot_coord(coords, 'o', color=cmap(5), markersize=10, markerfacecolor='none',label='Non-SEP')
xc=df['Lon(deg)'][mask_sep][mask_dh]
yc=df['Lat(deg)'][mask_sep][mask_dh]
xc_arr = xc.values * u.arcsec *5.33*2 # 单位被剥离，返回 ndarray
yc_arr = yc.values * u.arcsec *5.33*2
coords = SkyCoord(xc_arr, yc_arr, frame=blank_map.coordinate_frame)
ax2.plot_coord(coords, 'o', color=cmap(1), markersize=10, markerfacecolor='none',label='SEP')
ax2.set_title('DH-only',fontweight='bold')
ax2.set_xlabel(' ')
ax2.set_ylabel(' ')
ax2.tick_params(axis='x',labelbottom=False)
ax2.tick_params(axis='y',labelleft=False)
ax2.text(0.6,0.93,'SEPs:{:.0f}'.format(len(df['Lon(deg)'][mask_sep][mask_dh])),transform=ax2.transAxes,
        color=cmap(1),fontsize=9,fontweight='bold')
ax2.text(0.42,0.03,'Non-SEP:{:.0f}'.format(len(df['Lon(deg)'][mask_dh])-len(df['Lon(deg)'][mask_sep][mask_dh])),transform=ax2.transAxes,
        color=cmap(5),fontsize=9,fontweight='bold')
#ax2.legend(fontsize=8,loc='lower right')

ax3 = fig.add_axes([0.63, 0.53, 0.42, 0.42],  projection=blank_map)
#ax = fig.add_subplot(projection=blank_map)
blank_map.plot(axes=ax3)
blank_map.draw_limb(axes=ax3, color="k")
blank_map.draw_grid(axes=ax3, color="k")

mask_dh=df['TypeII-Cat']=='m-DH'

xc=df['Lon(deg)'][mask_nosep][mask_dh]
yc=df['Lat(deg)'][mask_nosep][mask_dh]
xc_arr = xc.values * u.arcsec *5.33*2 # 单位被剥离，返回 ndarray
yc_arr = yc.values * u.arcsec *5.33*2
coords = SkyCoord(xc_arr, yc_arr, frame=blank_map.coordinate_frame)
ax3.plot_coord(coords, 'o', color=cmap(5), markersize=10, markerfacecolor='none',label='Non-SEP')
xc=df['Lon(deg)'][mask_sep][mask_dh]
yc=df['Lat(deg)'][mask_sep][mask_dh]
xc_arr = xc.values * u.arcsec *5.33*2 # 单位被剥离，返回 ndarray
yc_arr = yc.values * u.arcsec *5.33*2
coords = SkyCoord(xc_arr, yc_arr, frame=blank_map.coordinate_frame)
ax3.plot_coord(coords, 'o', color=cmap(1), markersize=10, markerfacecolor='none',label='SEP')
ax3.set_title('m-DH',fontweight='bold')
ax3.set_xlabel(' ')
ax3.set_ylabel(' ')
ax3.text(0.6,0.93,'SEPs:{:.0f}'.format(len(df['Lon(deg)'][mask_sep][mask_dh])),transform=ax3.transAxes,
        color=cmap(1),fontsize=9,fontweight='bold')
ax3.text(0.42,0.03,'Non-SEPs:{:.0f}'.format(len(df['Lon(deg)'][mask_dh])-len(df['Lon(deg)'][mask_sep][mask_dh])),transform=ax3.transAxes,
        color=cmap(5),fontsize=9,fontweight='bold')
ax3.tick_params(axis='x',labelbottom=False)
ax3.tick_params(axis='y',labelleft=False)

ax4 = fig.add_axes([0.16, 0.05, 0.42, 0.42],  projection=blank_map)
#ax = fig.add_subplot(projection=blank_map)
blank_map.plot(axes=ax4)
blank_map.draw_limb(axes=ax4, color="k")
blank_map.draw_grid(axes=ax4, color="k")

mask_dh=df['TypeII-Cat']=='DH-km'

xc=df['Lon(deg)'][mask_nosep][mask_dh]
yc=df['Lat(deg)'][mask_nosep][mask_dh]
xc_arr = xc.values * u.arcsec *5.33*2 # 单位被剥离，返回 ndarray
yc_arr = yc.values * u.arcsec *5.33*2
coords = SkyCoord(xc_arr, yc_arr, frame=blank_map.coordinate_frame)
ax4.plot_coord(coords, 'o', color=cmap(5), markersize=10, markerfacecolor='none',label='Non-SEP')
xc=df['Lon(deg)'][mask_sep][mask_dh]
yc=df['Lat(deg)'][mask_sep][mask_dh]
xc_arr = xc.values * u.arcsec *5.33*2 # 单位被剥离，返回 ndarray
yc_arr = yc.values * u.arcsec *5.33*2
coords = SkyCoord(xc_arr, yc_arr, frame=blank_map.coordinate_frame)
ax4.plot_coord(coords, 'o', color=cmap(1), markersize=10, markerfacecolor='none',label='SEP')
ax4.set_title('DH-km',fontweight='bold')
ax4.text(0.6,0.93,'SEPs:{:.0f}'.format(len(df['Lon(deg)'][mask_sep][mask_dh])),transform=ax4.transAxes,
        color=cmap(1),fontsize=9,fontweight='bold')
ax4.text(0.42,0.03,'Non-SEPs:{:.0f}'.format(len(df['Lon(deg)'][mask_dh])-len(df['Lon(deg)'][mask_sep][mask_dh])),transform=ax4.transAxes,
        color=cmap(5),fontsize=9,fontweight='bold')
ax4.set_xlabel(' ')
ax4.set_ylabel(' ')


ax5 = fig.add_axes([0.47, 0.05, 0.42, 0.42],  projection=blank_map)
#ax = fig.add_subplot(projection=blank_map)
blank_map.plot(axes=ax5)
blank_map.draw_limb(axes=ax5, color="k")
blank_map.draw_grid(axes=ax5, color="k")

mask_dh=df['TypeII-Cat']=='m-DH-km'

xc=df['Lon(deg)'][mask_nosep][mask_dh]
yc=df['Lat(deg)'][mask_nosep][mask_dh]
xc_arr = xc.values * u.arcsec *5.33*2 # 单位被剥离，返回 ndarray
yc_arr = yc.values * u.arcsec *5.33*2
coords = SkyCoord(xc_arr, yc_arr, frame=blank_map.coordinate_frame)
ax5.plot_coord(coords, 'o', color=cmap(5), markersize=10, markerfacecolor='none',label='Non-SEP')
xc=df['Lon(deg)'][mask_sep][mask_dh]
yc=df['Lat(deg)'][mask_sep][mask_dh]
xc_arr = xc.values * u.arcsec *5.33*2 # 单位被剥离，返回 ndarray
yc_arr = yc.values * u.arcsec *5.33*2
coords = SkyCoord(xc_arr, yc_arr, frame=blank_map.coordinate_frame)
ax5.plot_coord(coords, 'o', color=cmap(1), markersize=10, markerfacecolor='none',label='SEP')
ax5.set_title('m-DH-km',fontweight='bold')
ax5.set_xlabel(' ')
ax5.set_ylabel(' ')
ax5.tick_params(axis='y',labelleft=False)
ax5.text(0.6,0.93,'SEPs:{:.0f}'.format(len(df['Lon(deg)'][mask_sep][mask_dh])),transform=ax5.transAxes,
        color=cmap(1),fontsize=9,fontweight='bold')
ax5.text(0.42,0.03,'Non-SEPs:{:.0f}'.format(len(df['Lon(deg)'][mask_dh])-len(df['Lon(deg)'][mask_sep][mask_dh])),transform=ax5.transAxes,
        color=cmap(5),fontsize=9,fontweight='bold')

'''ax6 = fig.add_axes([0.7, 0.05, 0.22, 0.42])  #projection=blank_map)
#ax = fig.add_subplot(projection=blank_map)
blank_map.plot(axes=ax6)
blank_map.draw_limb(axes=ax6, color="k")
blank_map.draw_grid(axes=ax6, color="k")

mask_dh=df['TypeII-Cat']=='m-DH-km'

xc=df['Lon(deg)'][mask_nosep][mask_dh]
yc=df['Lat(deg)'][mask_nosep][mask_dh]
xc_arr = xc.values * u.arcsec *5.33*2 # 单位被剥离，返回 ndarray
yc_arr = yc.values * u.arcsec *5.33*2
coords = SkyCoord(xc_arr, yc_arr, frame=blank_map.coordinate_frame)
ax6.plot_coord(coords, 'o', color=cmap(5), markersize=10, markerfacecolor='none',label='Non-SEP')
xc=df['Lon(deg)'][mask_sep][mask_dh]
yc=df['Lat(deg)'][mask_sep][mask_dh]
xc_arr = xc.values * u.arcsec *5.33*2 # 单位被剥离，返回 ndarray
yc_arr = yc.values * u.arcsec *5.33*2
coords = SkyCoord(xc_arr, yc_arr, frame=blank_map.coordinate_frame)
ax6.plot_coord(coords, 'o', color=cmap(1), markersize=10, markerfacecolor='none',label='SEP')
ax6.set_title('m-DH-km')
ax6.set_xlabel(' ')
ax6.set_ylabel(' ')
ax6.text(0.6,0.93,'SEPs:{:.0f}'.format(len(df['Lon(deg)'][mask_sep][mask_dh])),transform=ax6.transAxes,
        color=cmap(1),fontsize=9,fontweight='bold')
ax6.text(0.46,0.03,'Non-SEPs:{:.0f}'.format(len(df['Lon(deg)'][mask_dh])-len(df['Lon(deg)'][mask_sep][mask_dh])),transform=ax6.transAxes,
        color=cmap(5),fontsize=9,fontweight='bold')
ax6.tick_params(axis='y',labelleft=False)

ax.text(0.01,1.02,'(a)',transform=ax.transAxes,
        color='k',fontsize=14,alpha=1)
ax4.text(0.01,1.02,'(d)',transform=ax4.transAxes,
        color='k',fontsize=14,alpha=1)
ax2.text(0.01,1.02,'(b)',transform=ax2.transAxes,
     color='k',fontsize=14,alpha=1)
ax5.text(0.01,1.02,'(e)',transform=ax5.transAxes,
        color='k',fontsize=14,alpha=1)
ax3.text(0.01,1.02,'(c)',transform=ax3.transAxes,
        color='k',fontsize=14,alpha=1)

labels = ['m-only', 'DH-only','m-DH','DH-km','m-DH-km']
ax6.bar(labels[0], 100*2/2, color=cmap(1),alpha=1,facecolor='none',edgecolor=cmap(1),width=1.0,label='')
ax6.bar(labels[1], 100*2/2, color=cmap(1),alpha=1,facecolor='none',edgecolor=cmap(1),width=1.0)
ax6.bar(labels[2], 100*8/10, color=cmap(1),alpha=1,facecolor='none',edgecolor=cmap(1),width=1.0)
ax6.bar(labels[3], 100*7/10, color=cmap(1),alpha=1,facecolor='none',edgecolor=cmap(1),width=1.0)
ax6.bar(labels[4], 100*14/20, color=cmap(1),alpha=1,facecolor='none',edgecolor=cmap(1),width=1.0)
ax6.set_ylim(0,120)
ax6.text(0.01,1.02,'(f)',transform=ax6.transAxes,
        color='k',fontsize=14,alpha=1)
plt.tight_layout()'''
ax.text(0.01,1.02,'(a)',transform=ax.transAxes,
        color='k',fontsize=14,alpha=1)
ax4.text(0.01,1.02,'(d)',transform=ax4.transAxes,
        color='k',fontsize=14,alpha=1)
ax2.text(0.01,1.02,'(b)',transform=ax2.transAxes,
     color='k',fontsize=14,alpha=1)
ax5.text(0.01,1.02,'(e)',transform=ax5.transAxes,
        color='k',fontsize=14,alpha=1)
ax3.text(0.01,1.02,'(c)',transform=ax3.transAxes,
        color='k',fontsize=14,alpha=1)
plt.show()