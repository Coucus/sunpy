import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import astropy.units as u
from astropy.coordinates import SkyCoord
import matplotlib as mpl
import sunpy.map
from sunpy.coordinates import frames
data = np.full((10, 10), np.nan)
cmap = mpl.colormaps["viridis"].resampled(10)
# Define a reference coordinate and create a header using sunpy.map.make_fitswcs_header
skycoord = SkyCoord(0*u.arcsec, 0*u.arcsec, obstime='2013-10-28',
                    observer='earth', frame=frames.Helioprojective)

# Scale set to the following for solar limb to be in the field of view
header = sunpy.map.make_fitswcs_header(data, skycoord, scale=[220, 220]*u.arcsec/u.pixel)

# Use sunpy.map.Map to create the blank map
blank_map = sunpy.map.Map(data, header)
fig = plt.figure(figsize=(10,4),dpi=200)
ax = fig.add_subplot(131,  projection=blank_map)
blank_map.plot(axes=ax)
blank_map.draw_limb(axes=ax, color="k")
blank_map.draw_grid(axes=ax, color="k")
df = pd.read_excel('/Users/duan/Desktop/数据/HCSEPDB.xlsx')
mask_sep=df['SEP']=='Y'
mask_nosep=df['SEP']=='N'

mask_single=df['ARtype']==1
mask_multiple=df['ARtype']==2
mask_outside=df['ARtype']==3
xc=df['Lon(deg)'][mask_sep][mask_single]
yc=df['Lat(deg)'][mask_sep][mask_single]
xc_arr = xc.values * u.arcsec *5.33*2 # 单位被剥离，返回 ndarray
yc_arr = yc.values * u.arcsec *5.33*2

coords = SkyCoord(xc_arr, yc_arr, frame=blank_map.coordinate_frame)
ax.plot_coord(coords, 'o', color=cmap(1), markersize=10,
              markerfacecolor='none', label='SEP')
xc_no=df['Lon(deg)'][mask_nosep][mask_single]
yc_no=df['Lat(deg)'][mask_nosep][mask_single]
xc_arr_no = xc_no.values*u.arcsec*5.33*2
yc_arr_no = yc_no.values*u.arcsec*5.33*2
coords_no = SkyCoord(xc_arr_no, yc_arr_no, frame=blank_map.coordinate_frame)
ax.plot_coord(coords_no,'o',color=cmap(5),markersize=10,markerfacecolor='none',label='Non-SEP',alpha=0.8)
ax.set_title('Single')
ax.set_xlabel(' ')
ax.set_ylabel(' ')
#ax.legend()

ax1 = fig.add_subplot(132,  projection=blank_map)
blank_map.plot(axes=ax1)
blank_map.draw_limb(axes=ax1, color="k")
blank_map.draw_grid(axes=ax1, color="k")

xc=df['Lon(deg)'][mask_sep][mask_multiple]
yc=df['Lat(deg)'][mask_sep][mask_multiple]
xc_arr = xc.values * u.arcsec *5.33*2 # 单位被剥离，返回 ndarray
yc_arr = yc.values * u.arcsec *5.33*2

coords = SkyCoord(xc_arr, yc_arr, frame=blank_map.coordinate_frame)
ax1.plot_coord(coords, 'x', color=cmap(1), markersize=10, label='SEP',markeredgewidth=1.5)
xc_no=df['Lon(deg)'][mask_nosep][mask_multiple]
yc_no=df['Lat(deg)'][mask_nosep][mask_multiple]
xc_arr_no = xc_no.values*u.arcsec*5.33*2
yc_arr_no = yc_no.values*u.arcsec*5.33*2
coords_no = SkyCoord(xc_arr_no, yc_arr_no, frame=blank_map.coordinate_frame)
ax1.plot_coord(coords_no,'x',color=cmap(5),markersize=10,label='Non-SEP',markeredgewidth=1.5)
ax1.set_title('Multiple')
ax1.set_xlabel(' ')
ax1.set_ylabel(' ')

ax2 = fig.add_subplot(133,  projection=blank_map)
blank_map.plot(axes=ax2)
blank_map.draw_limb(axes=ax2, color="k")
blank_map.draw_grid(axes=ax2, color="k")

xc=df['Lon(deg)'][mask_sep][mask_outside]
yc=df['Lat(deg)'][mask_sep][mask_outside]
xc_arr = xc.values * u.arcsec *5.33*2 # 单位被剥离，返回 ndarray
yc_arr = yc.values * u.arcsec *5.33*2

coords = SkyCoord(xc_arr, yc_arr, frame=blank_map.coordinate_frame)
ax2.plot_coord(coords, '+', color=cmap(1), markersize=10, label='SEP',markeredgewidth=1.5)
xc_no=df['Lon(deg)'][mask_nosep][mask_outside]
yc_no=df['Lat(deg)'][mask_nosep][mask_outside]
xc_arr_no = xc_no.values*u.arcsec*5.33*2
yc_arr_no = yc_no.values*u.arcsec*5.33*2
coords_no = SkyCoord(xc_arr_no, yc_arr_no, frame=blank_map.coordinate_frame)
ax2.plot_coord(coords_no,'+',color=cmap(5),markersize=10,label='Non-SEP',markeredgewidth=1.5)
ax2.set_title('Outside')
ax2.set_xlabel(' ')
ax2.set_ylabel(' ')

plt.subplots_adjust(
    wspace=0.35,  # 水平间距
  # 垂直间距
)
plt.show()