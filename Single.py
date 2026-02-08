import matplotlib.pyplot as plt
import astropy.units as u
from astropy.io import fits
import sunpy.data.sample
import matplotlib.colors as colors
import numpy as np
import sunpy.map
from astropy.coordinates import SkyCoord,SkyOffsetFrame
import matplotlib.colors as mcolors
import matplotlib as mpl
from sunpy.map import Map
from sunpy.map.maputils import all_coordinates_from_map
cmap = mpl.cm.get_cmap("viridis", 10)
smap = mpl.cm.get_cmap("spring", 10)
amap = mpl.cm.get_cmap("cool", 15)
tmap = mpl.cm.get_cmap("winter", 10)

aia_131 = sunpy.map.Map('/Users/duan/Desktop/Pythonwork/Sunpy/single/aia.lev1_euv_12s.2011-08-04T034547Z.131.image_lev1.fits')
hmi = sunpy.map.Map('/Users/duan/Desktop/Pythonwork/Sunpy/single/hmi.M_45s.20110804_030045_TAI.2.magnetogram.fits')
hmi = hmi.rotate(method='scipy')
aia_1600 = sunpy.map.Map('/Users/duan/Desktop/Pythonwork/Sunpy/single/aia.lev1_uv_24s.2011-08-04T040707Z.1600.image_lev1.fits')

centerx = 500
centery = 230
bottom_left = [centerx-150, centery-150] * u.arcsec
top_right = [centerx+150, centery+150] * u.arcsec

aia_131_smap = aia_131.submap(SkyCoord(*bottom_left, frame=aia_131.coordinate_frame),
                               top_right=SkyCoord(*top_right, frame=aia_131.coordinate_frame))
hmi_smap = hmi.submap(SkyCoord(*bottom_left, frame=hmi.coordinate_frame),
                      top_right=SkyCoord(*top_right, frame=hmi.coordinate_frame))
aia_1600_smap = aia_1600.submap(SkyCoord(*bottom_left, frame=aia_1600.coordinate_frame),
                                 top_right=SkyCoord(*top_right, frame=aia_1600.coordinate_frame))

fig = plt.figure(figsize=(25, 25))
ax1 = fig.add_subplot(2, 2, 2, projection=aia_1600_smap)
ax2 = fig.add_subplot(2, 2, 1, projection=hmi_smap)
ax3 = fig.add_subplot(2, 2, 3, projection=aia_131_smap)


norm = mcolors.Normalize(vmin=-800, vmax=1000)
contours = aia_1600_smap.contour(1600 * u.DN)
for contour in contours:
    ax2.plot_coord(contour, color=smap(4), linewidth=3)

hmi_smap.plot(axes=ax2, norm=norm)
aia_131_smap.plot(axes=ax3, vmin=0, vmax=2000)
aia_1600_smap.plot(axes=ax1, vmin=0, vmax=2000)

ax1.tick_params(labelsize=30,length=7,width=2)
ax1.set_xlabel(' ', fontsize=35)  # 设置x轴标签
ax1.set_ylabel(' ', fontsize=35)  # 设置y轴标签
ax1.text(0.1 ,1.02, '{}'.format(ax1.get_title()),transform=ax1.transAxes,color='black',fontsize=35)
ax1.set_title(' ', fontsize=25)
ax1.text(0.0 ,1.02, r'$(b)$',transform=ax1.transAxes,color='black',fontsize=40)

ax2.tick_params(labelsize=30,length=7,width=2)
ax2.set_xlabel(' ', fontsize=35)  # 设置x轴标签
ax2.set_ylabel(ax2.get_ylabel(), fontsize=35)  # 设置y轴标签
ax2.text(0.15 ,1.02, 'HMI 2011-08-04 02:59:55',transform=ax2.transAxes,color='black',fontsize=35)
ax2.set_title(' ', fontsize=25)

ax2.text(0.0 ,1.02, r'$(a)$',transform=ax2.transAxes,color='black',fontsize=40)

ax3.tick_params(labelsize=30,length=7,width=2)
ax3.set_xlabel(ax3.get_xlabel(), fontsize=35)  # 设置x轴标签
ax3.set_ylabel(ax3.get_ylabel(), fontsize=35)  # 设置y轴标签
  # 设置标题
ax3.text(0.1 ,1.02, '{}'.format(ax3.get_title()),transform=ax3.transAxes,color='black',fontsize=35)
ax3.set_title(' ', fontsize=25)
ax3.text(0.0 ,1.02, r'$(c)$',transform=ax3.transAxes,color='black',fontsize=40)
ax3.text(1.34 ,1.01, 'LASCO C3 Running Difference',transform=ax3.transAxes,color='black',fontsize=35)
ax3.text(1.23 ,1.01, r'$(d)$',transform=ax3.transAxes,color='black',fontsize=40)

# 将角秒坐标转换为数据坐标系
xy = SkyCoord(520 * u.arcsec, 230 * u.arcsec, frame=hmi_smap.coordinate_frame)
xy_data = hmi_smap.world_to_pixel(xy)
xytext = SkyCoord(420 * u.arcsec, 250 * u.arcsec, frame=hmi_smap.coordinate_frame)
xytext_data = hmi_smap.world_to_pixel(xytext)

xy_data = (xy_data.x.value, xy_data.y.value)
xytext_data = (xytext_data.x.value, xytext_data.y.value)

ax2.annotate('$Ribbons$', xy=xy_data, xytext=xytext_data, fontsize=40, color=smap(4),
             arrowprops=dict(color=smap(4), arrowstyle='simple', lw=0.5))
xy4 = SkyCoord(370 * u.arcsec, 120 * u.arcsec, frame=hmi_smap.coordinate_frame)
xy4_data = hmi_smap.world_to_pixel(xy4)
xy4_data = (xy4_data.x.value, xy4_data.y.value)
ax2.annotate('$AR11261$', xy=xy4_data,fontsize=40, color=tmap(8))
xy2 = SkyCoord(460 * u.arcsec, -220 * u.arcsec, frame=hmi_smap.coordinate_frame)
xy2_data = hmi_smap.world_to_pixel(xy2)
xy2_data = (xy2_data.x.value, xy2_data.y.value)
xy2text = SkyCoord(380 * u.arcsec, -180 * u.arcsec, frame=hmi_smap.coordinate_frame)
xy2text_data = hmi_smap.world_to_pixel(xy2text)
xy2text_data = (xy2text_data.x.value, xy2text_data.y.value)
center_coord1 = SkyCoord(500 * u.arcsec, 200 * u.arcsec, frame=hmi_smap.coordinate_frame)
width1 = 260 * u.arcsec
height1 = 180 * u.arcsec
offset_frame = SkyOffsetFrame(origin=center_coord1)
rectangle1 = SkyCoord(lon=[-1/2, 1/2] * width1, lat=[-1/2, 1/2] * height1, frame=offset_frame)
hmi_smap.draw_quadrangle(
    rectangle1,
    axes=ax2,
    edgecolor=tmap(8),
    linestyle="--",
    linewidth=4,
    alpha=0.4
)



xy3 = SkyCoord(510 * u.arcsec, 200 * u.arcsec, frame=hmi_smap.coordinate_frame)
xy3_data = hmi_smap.world_to_pixel(xy3)
xy3_data = (xy3_data.x.value, xy3_data.y.value)
xy3text = SkyCoord(440 * u.arcsec, 150 * u.arcsec, frame=hmi_smap.coordinate_frame)
xy3text_data = hmi_smap.world_to_pixel(xy3text)
xy3text_data = (xy3text_data.x.value, xy3text_data.y.value)
ax3.annotate('$Flux\ rope$', xy=xy3_data, xytext=xy3text_data, fontsize=40, color=smap(6),
             arrowprops=dict(color=smap(6), arrowstyle='simple', lw=0.5))
ax1.grid(False)
ax2.grid(False)
ax3.grid(False)
'''m_seq = sunpy.map.Map(['/Users/duan/Desktop/Pythonwork/Sunpy/sample/C3-0.fts',
'/Users/duan/Desktop/Pythonwork/Sunpy/sample/C3-1.fts',
'/Users/duan/Desktop/Pythonwork/Sunpy/sample/C3-2.fts',
'/Users/duan/Desktop/Pythonwork/Sunpy/sample/C3-3.fts',
'/Users/duan/Desktop/Pythonwork/Sunpy/sample/C3-4.fts',
'/Users/duan/Desktop/Pythonwork/Sunpy/sample/C3-5.fts'
], sequence=True)
m_seq_running = sunpy.map.Map(
    [m - prev_m.quantity for m, prev_m in zip(m_seq[1:], m_seq[:-1])],
    sequence=True
)
pixel_coords = all_coordinates_from_map(m_seq[2])
solar_center = SkyCoord(0*u.deg, 0*u.deg, frame=m_seq_running[2].coordinate_frame)
pixel_radii = np.sqrt((pixel_coords.Tx-solar_center.Tx)**2 +
                      (pixel_coords.Ty-solar_center.Ty)**2)
mask_inner = pixel_radii < m_seq_running[2].rsun_obs*3.4
mask_outer = pixel_radii > m_seq_running[2].rsun_obs*30
final_mask = mask_inner + mask_outer
masked_lasco = Map(m_seq_running[1].data, m_seq_running[1].meta, mask=final_mask)
ax4 = fig.add_subplot(2,2,4,projection=masked_lasco)
occult_colormap = plt.get_cmap('Greys_r')
occult_colormap.set_bad('grey')
masked_lasco.plot(axes=ax4, norm=colors.Normalize(vmin=-30, vmax=30),cmap=occult_colormap)
ax4.tick_params(labelsize=25)
ax4.set_xlabel(ax4.get_xlabel(), fontsize=25)  # 设置x轴标签
ax4.set_ylabel(' ', fontsize=25)  # 设置y轴标签
ax4.set_title(' ', fontsize=25)
ax4.set_title('C3 Running Difference 2011-08-04 05:06:06',loc='right',fontsize=25)
ax4.text(0.0 ,1.01, r'$(d)$',transform=ax4.transAxes,color='black',fontsize=30)
masked_lasco.draw_limb()
plt.show()
plt.subplots_adjust(wspace=0.12, hspace=0.1,bottom=0.05, top=0.95, left=0.1, right=0.95)
#plt.savefig('/Users/duan/Desktop/FigLatex/Single.png')'''
plt.show()