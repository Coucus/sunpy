import matplotlib.colors
import matplotlib.pyplot as plt
from matplotlib.patches import ConnectionPatch
import astropy.units as u
from astropy.coordinates import SkyCoord
import sunpy.map
import numpy as np
from sunpy.map import Map
import matplotlib as mpl
cmap = mpl.cm.get_cmap("viridis", 10)
smap = mpl.cm.get_cmap("spring", 10)
amap = mpl.cm.get_cmap("cool", 15)
tmap = mpl.cm.get_cmap("winter", 10)
arcsecs = u.def_unit('arcsecs', u.arcsec)
# 启用自定义单位
u.add_enabled_units([arcsecs])
aia_171 = sunpy.map.Map('/Users/duan/Desktop/数据/liting_figure/fig1/aia.lev1_euv_12s.2024-08-25T094810Z.171.image_lev1.fits')
hmi = sunpy.map.Map('/Users/duan/Desktop/数据/liting_figure/fig1/hmi.M_45s.20240825_094800_TAI.2.magnetogram.fits')
hmi = hmi.rotate(method='scipy')
Iris0= sunpy.map.Map('/Users/duan/Desktop/数据/liting_figure/fig1/iris.1330.2024-08-25094751260.fits')
fig = plt.figure(figsize=(8,7),dpi=400)
bottom_left = [240, -230] * u.arcsec
top_right = [390, -80] * u.arcsec
hpc_coords = sunpy.map.all_coordinates_from_map(aia_171)
mask = ~sunpy.map.coordinate_is_on_solar_disk(hpc_coords)
aia171_big = sunpy.map.Map(aia_171.data, aia_171.meta, mask=0)

left_corner = SkyCoord(Tx=240*u.arcsec, Ty=-230*u.arcsec, frame=aia171_big.coordinate_frame)
right_corner = SkyCoord(Tx=390*u.arcsec, Ty=-80*u.arcsec, frame=aia171_big.coordinate_frame)
left_corner1 = SkyCoord(Tx=260*u.arcsec, Ty=-190*u.arcsec, frame=aia171_big.coordinate_frame)
right_corner1 = SkyCoord(Tx=350*u.arcsec, Ty=-155*u.arcsec, frame=aia171_big.coordinate_frame)
ax1 = fig.add_axes([0.14, 0.55, 0.38, 0.38],projection=aia171_big)
ax1.text(0.0 ,1.04, r'$A$',transform=ax1.transAxes,color='black',fontsize=20)

#ax1 = fig.add_subplot(221, )
aia171_big.plot(axes=ax1)
aia171_big.draw_quadrangle(left_corner, top_right=right_corner, edgecolor=cmap(6), lw=2,alpha=0.9)
aia_small = hmi.submap(left_corner, top_right=right_corner)
ax1.set_xlabel(' ',fontsize=15)
ax1.set_ylabel('Solar Y',fontsize=15)
ax1.set_title(' ')
lon, lat = ax1.coords[0], ax1.coords[1]
lon.frame.set_linewidth(1)
lat.frame.set_linewidth(1)
lon.set_axislabel(' ',fontsize=15)
lon.set_ticks_position('b')
lat.set_axislabel(' ',fontsize=15)
lat.set_axislabel_position('l')
lat.set_ticks_position('l')
lat.set_ticklabel_position('l')

#for coord in ax1.coords:
    #coord.frame.set_linewidth(0)
    #coord.set_ticks_visible(False)
    #coord.set_ticklabel_visible(False)
ax2 = fig.add_axes([0.55, 0.55, 0.38, 0.38],projection=aia_small)
#ax2 = fig.add_subplot(222, projection=aia_small)
aia_small.plot(axes=ax2,vmin=-800, vmax=800)
lon, lat = ax2.coords[0], ax2.coords[1]
lon.frame.set_linewidth(1)
lat.frame.set_linewidth(1)
lon.set_axislabel(' ',fontsize=15)
lon.set_ticks_position('b')
lat.set_axislabel(' ',fontsize=15)
lat.set_axislabel_position('l')
lat.set_ticks_position('l')
lat.set_ticklabel_position('l')
ax2.grid(alpha=0)
ax2.set_title(' ')


ax1.grid(False)
xpix, ypix = aia171_big.wcs.world_to_pixel(right_corner)
con1 = ConnectionPatch(
    (0, 1), (xpix, ypix), 'axes fraction', 'data', axesA=ax2, axesB=ax1,
    arrowstyle='-', color=cmap(6), lw=2,alpha=0.9
)
xpix, ypix = aia171_big.wcs.world_to_pixel(
    SkyCoord(right_corner.Tx, left_corner.Ty, frame=aia171_big.coordinate_frame))
con2 = ConnectionPatch(
    (0, 0), (xpix, ypix), 'axes fraction', 'data', axesA=ax2, axesB=ax1,
    arrowstyle='-', color=cmap(6), lw=2,alpha=0.9
)
ax2.add_artist(con1)
ax2.add_artist(con2)

aia_171_sub = aia_171.submap(left_corner, top_right=right_corner)
aia_171_sub_1= aia_171.submap(left_corner1, top_right=right_corner1)
contours = aia_171_sub_1.contour(2500 * u.DN)
for contour in contours:
    ax2.plot_coord(contour, color=smap(4), linewidth=1)
ax3 =  fig.add_axes([0.14, 0.08, 0.38, 0.38],projection=aia_171_sub)
aia_171_sub.plot(axes=ax3)
ax3.grid(False)
ax3.set_xlabel('Solar X',fontsize=15)
ax3.set_ylabel('Solar Y',fontsize=15)
ax3.set_title(' ')
left_corner = SkyCoord(Tx=260*u.arcsec, Ty=-188*u.arcsec, frame=aia_171_sub.coordinate_frame)
right_corner = SkyCoord(Tx=305*u.arcsec, Ty=-143*u.arcsec, frame=aia_171_sub.coordinate_frame)
aia_171_sub.draw_quadrangle(left_corner, top_right=right_corner, edgecolor=cmap(6), lw=2,alpha=0.9)
Iris0_sub = Iris0.submap(left_corner, top_right=right_corner)
log_data_0 = np.log(Iris0_sub.data+10)
log_Iris0_smap = Map(log_data_0, Iris0_sub.meta)
ax4 = fig.add_axes([0.55, 0.08, 0.38, 0.38],projection=Iris0_sub)
log_Iris0_smap.plot(axes=ax4, cmap='euvi195',vmin=1,vmax=6.5)
ax4.grid(False)
ax4.set_ylabel(' ', fontsize=25)
xpix, ypix = aia_171_sub.wcs.world_to_pixel(right_corner)
con1 = ConnectionPatch(
    (0, 1), (xpix, ypix), 'axes fraction', 'data', axesA=ax4, axesB=ax3,
    arrowstyle='-', color=cmap(6), lw=2,alpha=0.9
)
xpix, ypix = aia_171_sub.wcs.world_to_pixel(
    SkyCoord(right_corner.Tx, left_corner.Ty, frame=aia_171_sub.coordinate_frame))
con2 = ConnectionPatch(
    (0, 0), (xpix, ypix), 'axes fraction', 'data', axesA=ax4, axesB=ax3,
    arrowstyle='-', color=cmap(6), lw=2,alpha=0.9
)
ax4.add_artist(con1)
ax4.add_artist(con2)
ax4.set_title(' ')
lon, lat = ax4.coords[0], ax4.coords[1]
lon.frame.set_linewidth(1)
lat.frame.set_linewidth(1)
lon.set_axislabel(' ',fontsize=15)

lat.set_axislabel('Solar-X',fontsize=15)
lat.set_axislabel_position('l')
lat.set_ticks_position('l')
lat.set_ticklabel_position('l')
left_corner = SkyCoord(Tx=285*u.arcsec, Ty=-172*u.arcsec, frame=Iris0_sub.coordinate_frame)
right_corner = SkyCoord(Tx=303*u.arcsec, Ty=-162*u.arcsec, frame=Iris0_sub.coordinate_frame)
'''left_corner = SkyCoord(Tx=280*u.arcsec, Ty=-180*u.arcsec, frame=Iris0_sub.coordinate_frame)
right_corner = SkyCoord(Tx=304*u.arcsec, Ty=-156*u.arcsec, frame=Iris0_sub.coordinate_frame)'''
log_Iris0_smap.draw_quadrangle(left_corner, top_right=right_corner, edgecolor='white', lw=2,alpha=0.8)
Iris0_sub_2  = Iris0.submap(left_corner, top_right=right_corner)
'''ax5 = fig.add_axes([0.65, 0.12, 0.25, 0.25],projection=Iris0_sub_2)
log_data_1 = np.log(Iris0_sub_2.data+2)
log_Iris0_smap_2 = Map(log_data_1, Iris0_sub_2.meta)
log_Iris0_smap_2.plot(axes=ax5, cmap='euvi195',vmin=0,vmax=6.5)

ax5.grid(False)
ax5.set_title(' ')
ax5.set_ylabel(' ', fontsize=25)
xpix, ypix = Iris0_sub.wcs.world_to_pixel(right_corner)
con1 = ConnectionPatch(
    (0, 1), (xpix, ypix), 'axes fraction', 'data', axesA=ax5, axesB=ax4,
    arrowstyle='-', color=cmap(6), lw=2,alpha=0.8
)
xpix, ypix = Iris0_sub.wcs.world_to_pixel(
    SkyCoord(right_corner.Tx, left_corner.Ty, frame=Iris0_sub.coordinate_frame))
con2 = ConnectionPatch(
    (0, 0), (xpix, ypix), 'axes fraction', 'data', axesA=ax5, axesB=ax4,
    arrowstyle='-', color=cmap(6), lw=2, alpha=0.8
)
ax5.add_artist(con1)
ax5.add_artist(con2)
lon, lat = ax5.coords[0], ax5.coords[1]
lon.frame.set_linewidth(1)
lat.frame.set_linewidth(1)
lon.set_axislabel(' ',fontsize=15)
lon.set_ticks_position('b')
lat.set_axislabel(' ',fontsize=15)
lat.set_axislabel_position('r')
lat.set_ticks_position('r')
lat.set_ticklabel_position('r')
left_corner = SkyCoord(Tx=285*u.arcsec, Ty=-172*u.arcsec, frame=Iris0_sub.coordinate_frame)
right_corner = SkyCoord(Tx=303*u.arcsec, Ty=-162*u.arcsec, frame=Iris0_sub.coordinate_frame)
log_Iris0_smap_2.draw_quadrangle(left_corner, top_right=right_corner, edgecolor=cmap(6), lw=2,alpha=0.8)'''
ax2.text(0.0 ,1.04, r'$B$',transform=ax2.transAxes,color='black',fontsize=20)
ax3.text(0.0 ,1.04, r'$C$',transform=ax3.transAxes,color='black',fontsize=20)
ax4.text(0.0 ,1.04, r'$D$',transform=ax4.transAxes,color='black',fontsize=20)
#ax5.text(0.0 ,1.04, r'$e$',transform=ax5.transAxes,color='black',fontsize=20)

ax1.text(0.05 ,0.9, r'$AIA\ 171\ \AA$ 09:48:09 UT',transform=ax1.transAxes,color='white',fontsize=12)
ax2.text(0.05 ,0.9, r'$Magnetogram$ 09:47:05 UT',transform=ax2.transAxes,color='white',fontsize=12)
ax3.text(0.2 ,0.45, r'$ER$',transform=ax3.transAxes,color='white',fontsize=14)
ax2.text(0.25,0.3, r'$ER$',transform=ax2.transAxes,color=smap(4),fontsize=14)
ax2.text(0.6 ,0.45, r'$WR$',transform=ax2.transAxes,color=smap(4),fontsize=14)
ax4.text(0.7 ,0.5, r'$ER$',transform=ax4.transAxes,color='white',fontsize=14)
ax3.text(0.6 ,0.29, r'$WR$',transform=ax3.transAxes,color='white',fontsize=14)
ax3.text(0.05 ,0.9, r'$AIA\ 171\ \AA$ 09:48:09 UT',transform=ax3.transAxes,color='white',fontsize=12)
ax4.text(0.05 ,0.9, r'$SJI\ 1330\ \AA$ 09:47:51 UT',transform=ax4.transAxes,color='white',fontsize=12)
#ax5.text(0.05 ,0.9, r'$SJI\ 1330\ \AA$ 09:47:51UT',transform=ax5.transAxes,color='white',fontsize=12)

#ax5.set_xlabel('Solar-X',)
lon, lat = ax3.coords[0], ax3.coords[1]
lon.frame.set_linewidth(1)
lat.frame.set_linewidth(1)
lon.set_axislabel(' ',fontsize=15)
lon.set_ticks_position('b')
lat.set_axislabel(' ',fontsize=15)
lat.set_axislabel_position('l')
lat.set_ticks_position('l')
lat.set_ticklabel_position('l')
lon, lat = ax4.coords[0], ax4.coords[1]
lon.frame.set_linewidth(1)
lat.frame.set_linewidth(1)
lon.set_axislabel(' ',fontsize=15)
lon.set_ticks_position('b')
lat.set_axislabel(' ',fontsize=15)
lat.set_axislabel_position('l')
lat.set_ticks_position('l')
lat.set_ticklabel_position('l')
ax4.set_xlabel('Solar-X',fontsize=14)
ax3.set_xlabel('Solar-X',fontsize=14)
ax3.set_ylabel('Solar-Y',fontsize=14)
ax1.set_ylabel('Solar-Y',fontsize=14)
plt.show()