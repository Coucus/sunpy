import matplotlib.pyplot as plt
import astropy.units as u
from astropy.io import fits
import sunpy.data.sample
import matplotlib.colors as colors
import numpy as np
import sunpy.visualization.colormaps as cm
import sunpy.map
from astropy.coordinates import SkyCoord,SkyOffsetFrame
import matplotlib.colors as mcolors
import matplotlib as mpl
from sunpy.map import Map
from sunpy.map.maputils import all_coordinates_from_map

arcsecs = u.def_unit('arcsecs', u.arcsec)

# 启用自定义单位
u.add_enabled_units([arcsecs])

# 使用自定义单位

cmap = mpl.cm.get_cmap("viridis", 100)
smap = mpl.cm.get_cmap("spring", 10)
amap = mpl.cm.get_cmap("cool", 15)
tmap = mpl.cm.get_cmap("winter", 10)

aia_131 = sunpy.map.Map('/Users/duan/Desktop/数据/liting/fig1/JSOC_20250412_007742/aia.lev1_euv_12s.2024-08-25T094944Z.131.image_lev1.fits')
hmi = sunpy.map.Map('/Users/duan/Desktop/数据/liting/fig1/JSOC_20250412_007877/hmi.M_45s.20240825_094800_TAI.2.magnetogram.fits')
hmi = hmi.rotate(method='scipy')
aia_304 = sunpy.map.Map('/Users/duan/Desktop/数据/liting/fig1/JSOC_20250412_008055/aia.lev1_euv_12s.2024-08-25T094807Z.304.image_lev1.fits')
Iris0= sunpy.map.Map('/Users/duan/Desktop/数据/liting/fig1/iris.1330.2024-08-25094733112.fits')
Iris1= sunpy.map.Map('/Users/duan/Desktop/数据/liting/fig1/iris.1330.2024-08-25094751260.fits')
Iris2= sunpy.map.Map('/Users/duan/Desktop/数据/liting/fig1/iris.1330.2024-08-25094821322.fits')

bottom_left = [190, -208] * u.arcsec
top_right = [410, -110] * u.arcsec

aia_131_smap = aia_131.submap(SkyCoord(*bottom_left, frame=aia_131.coordinate_frame),
                               top_right=SkyCoord(*top_right, frame=aia_131.coordinate_frame))
hmi_smap = hmi.submap(SkyCoord(*bottom_left, frame=hmi.coordinate_frame),
                      top_right=SkyCoord(*top_right, frame=hmi.coordinate_frame))
aia_304_smap = aia_304.submap(SkyCoord(*bottom_left, frame=aia_304.coordinate_frame),
                                 top_right=SkyCoord(*top_right, frame=aia_304.coordinate_frame))
Iris_bl = [260, -180] * u.arcsec
Iris_tr = [305, -160] * u.arcsec
Iris0_smap = Iris0.submap(SkyCoord(*Iris_bl, frame=Iris0.coordinate_frame),
                               top_right=SkyCoord(*Iris_tr, frame=Iris0.coordinate_frame))
Iris1_smap = Iris1.submap(SkyCoord(*Iris_bl, frame=Iris0.coordinate_frame),
                               top_right=SkyCoord(*Iris_tr, frame=Iris0.coordinate_frame)
)
Iris2_smap = Iris2.submap(SkyCoord(*Iris_bl, frame=Iris0.coordinate_frame),
                               top_right=SkyCoord(*Iris_tr, frame=Iris0.coordinate_frame)
)
fig = plt.figure(figsize=(15, 10))
ax1 = fig.add_subplot(3, 3, 1, projection=aia_304_smap)
ax4 = fig.add_subplot(3, 3, 4, projection=aia_131_smap)
ax7 = fig.add_subplot(3, 3, 7, projection=hmi_smap)
ax2 = fig.add_subplot(3, 3, 2, projection=Iris0_smap)
ax5 = fig.add_subplot(3, 3, 5, projection=Iris1_smap)
ax8 = fig.add_subplot(3, 3, 8, projection=Iris2_smap)
norm = mcolors.Normalize(vmin=-800, vmax=1000)


hmi_smap.plot(axes=ax7, norm=norm)
aia_131_smap.plot(axes=ax4, vmin=0, vmax=2000)
aia_304_smap.plot(axes=ax1, vmin=0, vmax=2000)
log_data_0 = np.log(Iris0_smap.data+2)  # 避免除零问题
log_data_1 = np.log(Iris1_smap.data+2)
log_data_2 = np.log(Iris2_smap.data+2)
log_Iris0_smap = Map(log_data_0, Iris0_smap.meta)
log_Iris1_smap = Map(log_data_1, Iris1_smap.meta)
log_Iris2_smap = Map(log_data_2, Iris2_smap.meta)

# 绘制对数图像
log_Iris0_smap.plot(axes=ax2, cmap='euvi195',vmin=0,vmax=6.5)
log_Iris1_smap.plot(axes=ax5, cmap='euvi195',vmin=0,vmax=6.5)
log_Iris2_smap.plot(axes=ax8, cmap='euvi195',vmin=0,vmax=6.5)

center_coord1 = SkyCoord(286 * u.arcsec, -170 * u.arcsec, frame=hmi_smap.coordinate_frame)
width1 = 45 * u.arcsec
height1 = 22 * u.arcsec
offset_frame = SkyOffsetFrame(origin=center_coord1)
rectangle1 = SkyCoord(lon=[-1/2, 1/2] * width1, lat=[-1/2, 1/2] * height1, frame=offset_frame)
aia_304_smap.draw_quadrangle(
    rectangle1,
    axes=ax1,
    edgecolor='white',
    linestyle="--",
    linewidth=2 ,
    alpha=0.7
)
center_coord2 = SkyCoord(296 * u.arcsec, -168 * u.arcsec, frame=Iris0.coordinate_frame)
width2 = 15 * u.arcsec
height2 = 8 * u.arcsec
offset_frame = SkyOffsetFrame(origin=center_coord2)
rectangle2 = SkyCoord(lon=[-1/2, 1/2] * width2, lat=[-1/2, 1/2] * height2, frame=offset_frame)
Iris0.draw_quadrangle(
    rectangle2,
    axes=ax2,
    edgecolor='white',
    linestyle="--",
    linewidth=2 ,
    alpha=0.7
)
ax1.grid(False)
ax4.grid(False)
ax7.grid(False)
ax2.grid(False)
ax5.grid(False)
ax8.grid(False)
ax1.set_xlabel(' ', fontsize=25)
ax4.set_xlabel(' ', fontsize=25)
ax2.set_xlabel(' ', fontsize=25)  # 设置x轴标签
ax2.set_ylabel(' ', fontsize=25)
ax5.set_xlabel(' ', fontsize=25)  # 设置x轴标签
ax5.set_ylabel(' ', fontsize=25)
ax8.set_ylabel(' ', fontsize=25)  # 设置x轴标签

# 设置y轴标签

'''data = Iris0[0].data
norm = mcolors.Normalize(vmin=0, vmax=70)
ax2= fig.add_subplot(3, 3, 2)
ax2.imshow(data,norm=norm)
'''

plt.tight_layout()
plt.subplots_adjust(wspace=0.2, hspace=-0.36)
plt.show()