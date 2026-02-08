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
fig = plt.figure(dpi=200)
ax = fig.add_subplot(projection=blank_map)
blank_map.plot(axes=ax)
blank_map.draw_limb(axes=ax, color="k")
blank_map.draw_grid(axes=ax, color="k")
df = pd.read_excel('/Users/duan/Desktop/数据/HCSEPDB.xlsx')
mask_sep=df['SEP']=='Y'
mask_nosep=df['SEP']=='N'
mask_radio=df['TypeII-Cat']!='no'
xc=df['Lon(deg)'][mask_sep][mask_radio]
yc=df['Lat(deg)'][mask_sep][mask_radio]
xc_arr = xc.values * u.arcsec *5.33*2 # 单位被剥离，返回 ndarray
yc_arr = yc.values * u.arcsec *5.33*2

coords = SkyCoord(xc_arr, yc_arr, frame=blank_map.coordinate_frame)
ax.plot_coord(coords, 'o', color=cmap(1), markersize=10,
              markerfacecolor='none', label='SEP')
xc_no=df['Lon(deg)'][mask_nosep][mask_radio]
yc_no=df['Lat(deg)'][mask_nosep][mask_radio]
xc_arr_no = xc_no.values*u.arcsec*5.33*2
yc_arr_no = yc_no.values*u.arcsec*5.33*2
coords_no = SkyCoord(xc_arr_no, yc_arr_no, frame=blank_map.coordinate_frame)
ax.plot_coord(coords_no,'o',color=cmap(5),markersize=10,markerfacecolor='none',label='Non-SEP',alpha=0.8)
ax.set_title('Plotting fixed points on a blank map')
ax.legend()
plt.show()