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
import matplotlib.image as mpimg
cmap = mpl.cm.get_cmap("viridis", 10)
smap = mpl.cm.get_cmap("spring", 10)
amap = mpl.cm.get_cmap("cool", 15)
tmap = mpl.cm.get_cmap("winter", 10)

aia_131 = sunpy.map.Map('/Users/duan/Desktop/Pythonwork/Sunpy/sample/aia.lev1_euv_12s.2014-04-18T115010Z.131.image_lev1.fits')
hmi = sunpy.map.Map('/Users/duan/Desktop/Pythonwork/Sunpy/sample/hmi.M_45s.20140418_120000_TAI.2.magnetogram.fits')
hmi = hmi.rotate(method='scipy')
aia_1600 = sunpy.map.Map('/Users/duan/Desktop/Pythonwork/Sunpy/sample/aia.lev1_uv_24s.2014-04-18T124730Z.1600.image_lev1.fits')

centerx = 500
centery = -150
bottom_left = [centerx-150, centery-150] * u.arcsec
top_right = [centerx+150, centery+150] * u.arcsec

aia_131_smap = aia_131.submap(SkyCoord(*bottom_left, frame=aia_131.coordinate_frame),
                               top_right=SkyCoord(*top_right, frame=aia_131.coordinate_frame))
hmi_smap = hmi.submap(SkyCoord(*bottom_left, frame=hmi.coordinate_frame),
                      top_right=SkyCoord(*top_right, frame=hmi.coordinate_frame))
aia_1600_smap = aia_1600.submap(SkyCoord(*bottom_left, frame=aia_1600.coordinate_frame),
                                 top_right=SkyCoord(*top_right, frame=aia_1600.coordinate_frame))

fig = plt.figure(figsize=(38, 38))

ax1 = fig.add_subplot(2, 3, 2, projection=hmi_smap)
ax3 = fig.add_subplot(2, 3, 5, projection=aia_131_smap)


norm = mcolors.Normalize(vmin=-800, vmax=1000)
contours = aia_1600_smap.contour(800 * u.DN)
for contour in contours:
    ax1.plot_coord(contour, color=smap(4), linewidth=3)

hmi_smap.plot(axes=ax1, norm=norm)
aia_131_smap.plot(axes=ax3, vmin=0, vmax=2000)


'''ax2.tick_params(labelsize=35,length=7,width=2)
ax2.set_xlabel(' ', fontsize=25)  # 设置x轴标签
ax2.set_ylabel(' ', fontsize=25)  # 设置y轴标签
ax2.text(0.1 ,1.02, '{}'.format(ax2.get_title()),transform=ax2.transAxes,color='black',fontsize=35)
ax2.set_title(' ', fontsize=25)
ax2.text(0.0 ,1.02, r'$(b)$',transform=ax2.transAxes,color='black',fontsize=40)'''

ax1.tick_params(labelsize=35,length=7,width=2)
ax1.set_xlabel(' ', fontsize=25)  # 设置x轴标签
ax1.set_ylabel(' ', fontsize=35)  # 设置y轴标签
ax1.text(0.13 ,1.05, 'HMI Mag. 2014-04-18 11:59:04',transform=ax1.transAxes,color='black',fontsize=36)
ax1.set_title(' ', fontsize=25)
ax1.text(0.0 ,1.05, r'$(d)$',transform=ax1.transAxes,color='black',fontsize=40)

ax3.tick_params(labelsize=35,length=7,width=2)
ax3.set_xlabel(ax3.get_xlabel(), fontsize=35)  # 设置x轴标签
ax3.set_ylabel(' ', fontsize=35)  # 设置y轴标签
ax3.text(0.13 ,1.05, '{}'.format(ax3.get_title()),transform=ax3.transAxes,color='black',fontsize=36)
ax3.set_title(' ', fontsize=25)
ax3.text(0.0 ,1.05, r'$(e)$',transform=ax3.transAxes,color='black',fontsize=40)
ax3.text(0.0 ,-0.3, r'$(f)$',transform=ax3.transAxes,color='black',fontsize=40)
'''ax3.text(0.13 ,-0.3, 'LASCO C3 Running Difference',transform=ax3.transAxes,color='black',fontsize=36)'''
ax1.grid(False)
ax3.grid(False)



# 将角秒坐标转换为数据坐标系
xy = SkyCoord(430 * u.arcsec, -120 * u.arcsec, frame=hmi_smap.coordinate_frame)
xy_data = hmi_smap.world_to_pixel(xy)
xytext = SkyCoord(355 * u.arcsec, -170 * u.arcsec, frame=hmi_smap.coordinate_frame)
xytext_data = hmi_smap.world_to_pixel(xytext)

xy_data = (xy_data.x.value, xy_data.y.value)
xytext_data = (xytext_data.x.value, xytext_data.y.value)

ax1.annotate('$Ribbons$', xy=xy_data, xytext=xytext_data, fontsize=40, color=smap(4),
             arrowprops=dict(color=smap(4), arrowstyle='simple', lw=0.5))
xy4 = SkyCoord(480 * u.arcsec, -63 * u.arcsec, frame=hmi_smap.coordinate_frame)
xy4_data = hmi_smap.world_to_pixel(xy4)
xy4_data = (xy4_data.x.value, xy4_data.y.value)
ax1.annotate('$AR12037$', xy=xy4_data,fontsize=40, color=tmap(8))
xy2 = SkyCoord(460 * u.arcsec, -220 * u.arcsec, frame=hmi_smap.coordinate_frame)
xy2_data = hmi_smap.world_to_pixel(xy2)
xy2_data = (xy2_data.x.value, xy2_data.y.value)
xy2text = SkyCoord(380 * u.arcsec, -180 * u.arcsec, frame=hmi_smap.coordinate_frame)
xy2text_data = hmi_smap.world_to_pixel(xy2text)
xy2text_data = (xy2text_data.x.value, xy2text_data.y.value)
center_coord1 = SkyCoord(500 * u.arcsec, -80 * u.arcsec, frame=hmi_smap.coordinate_frame)
width1 = 150 * u.arcsec
height1 = 65 * u.arcsec
offset_frame = SkyOffsetFrame(origin=center_coord1)
rectangle1 = SkyCoord(lon=[-1/2, 1/2] * width1, lat=[-1/2, 1/2] * height1, frame=offset_frame)
hmi_smap.draw_quadrangle(
    rectangle1,
    axes=ax1,
    edgecolor=tmap(8),
    linestyle="--",
    linewidth=4 ,
    alpha=0.4
)
center_coord2 = SkyCoord(500 * u.arcsec, -220 * u.arcsec, frame=hmi_smap.coordinate_frame)
width2 = 200 * u.arcsec
height2 = 100 * u.arcsec
offset_frame = SkyOffsetFrame(origin=center_coord2)
rectangle2 = SkyCoord(lon=[-1/2, 1/2] * width2, lat=[-1/2, 1/2] * height2, frame=offset_frame)
hmi_smap.draw_quadrangle(
    rectangle2,
    axes=ax1,
    edgecolor=tmap(8),
    linestyle="--",
    linewidth=4,
    alpha=0.4
)
xy5 = SkyCoord(510 * u.arcsec, -260 * u.arcsec, frame=hmi_smap.coordinate_frame)
xy5_data = hmi_smap.world_to_pixel(xy5)
xy5_data = (xy5_data.x.value, xy5_data.y.value)
ax1.annotate('$AR12036$', xy=xy5_data,fontsize=40, color=tmap(8))

ax1.annotate(' ', xy=xy2_data, xytext=xy2text_data, fontsize=40, color=smap(4),
             arrowprops=dict(color=smap(4), arrowstyle='simple', lw=0.5))
xy3 = SkyCoord(500 * u.arcsec, -200 * u.arcsec, frame=hmi_smap.coordinate_frame)
xy3_data = hmi_smap.world_to_pixel(xy3)
xy3_data = (xy3_data.x.value, xy3_data.y.value)
xy3text = SkyCoord(440 * u.arcsec, -150 * u.arcsec, frame=hmi_smap.coordinate_frame)
xy3text_data = hmi_smap.world_to_pixel(xy3text)
xy3text_data = (xy3text_data.x.value, xy3text_data.y.value)
ax3.annotate('$Flux\ rope$', xy=xy3_data, xytext=xy3text_data, fontsize=40, color=smap(6),
             arrowprops=dict(color=smap(6), arrowstyle='simple', lw=0.5))

#single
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

ax2 = fig.add_subplot(2, 3, 1, projection=hmi_smap)
ax4 = fig.add_subplot(2, 3, 4, projection=aia_131_smap)

norm = mcolors.Normalize(vmin=-800, vmax=1000)
contours = aia_1600_smap.contour(1600 * u.DN)
for contour in contours:
    ax2.plot_coord(contour, color=smap(4), linewidth=3)

hmi_smap.plot(axes=ax2, norm=norm)
aia_131_smap.plot(axes=ax4, vmin=0, vmax=2000)




ax2.tick_params(labelsize=35,length=7,width=2)
ax2.set_xlabel(' ', fontsize=35)  # 设置x轴标签
ax2.set_ylabel(ax2.get_ylabel(), fontsize=35)  # 设置y轴标签
ax2.text(0.13 ,1.05, 'HMI Mag. 2011-08-04 02:59:55',transform=ax2.transAxes,color='black',fontsize=35)
ax2.set_title(' ', fontsize=25)

ax2.text(0.0 ,1.05, r'$(a)$',transform=ax2.transAxes,color='black',fontsize=40)

ax4.tick_params(labelsize=35,length=7,width=2)
ax4.set_xlabel(ax4.get_xlabel(), fontsize=35)  # 设置x轴标签
ax4.set_ylabel(ax4.get_ylabel(), fontsize=35)  # 设置y轴标签
  # 设置标题
ax4.text(0.13 ,1.05, '{}'.format(ax4.get_title()),transform=ax4.transAxes,color='black',fontsize=35)
ax4.set_title(' ', fontsize=25)
ax4.text(0.0 ,1.05, r'$(b)$',transform=ax4.transAxes,color='black',fontsize=40)
'''ax4.text(0.13 ,-0.3, 'LASCO C3 Running Difference',transform=ax4.transAxes,color='black',fontsize=35)'''
ax4.text(0.0 ,-0.3, r'$(c)$',transform=ax4.transAxes,color='black',fontsize=40)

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
ax4.annotate('$Flux\ rope$', xy=xy3_data, xytext=xy3text_data, fontsize=40, color=smap(6),
             arrowprops=dict(color=smap(6), arrowstyle='simple', lw=0.5))
ax4.grid(False)
ax2.grid(False)


#Outside
aia_304 = sunpy.map.Map('/Users/duan/Desktop/Pythonwork/Sunpy/AR-quiet/aia.lev1_euv_12s.2012-08-31T192009Z.304.image_lev1.fits')
hmi = sunpy.map.Map('/Users/duan/Desktop/Pythonwork/Sunpy/AR-quiet/hmi.M_45s.20120831_190000_TAI.2.magnetogram.fits')
hmi = hmi.rotate(method='scipy')
aia_1600 = sunpy.map.Map('/Users/duan/Desktop/Pythonwork/Sunpy/AR-quiet/aia.lev1_uv_24s.2012-08-31T194930Z.1600.image_lev1.fits')

centerx = -620
centery = -360
bottom_left = [centerx-150, centery-150] * u.arcsec
top_right = [centerx+150, centery+150] * u.arcsec

aia_304_smap = aia_304.submap(SkyCoord(*bottom_left, frame=aia_304.coordinate_frame),
                               top_right=SkyCoord(*top_right, frame=aia_304.coordinate_frame))
hmi_smap = hmi.submap(SkyCoord(*bottom_left, frame=hmi.coordinate_frame),
                      top_right=SkyCoord(*top_right, frame=hmi.coordinate_frame))
aia_1600_smap = aia_1600.submap(SkyCoord(*bottom_left, frame=aia_1600.coordinate_frame),
                                 top_right=SkyCoord(*top_right, frame=aia_1600.coordinate_frame))


ax5 = fig.add_subplot(2, 3, 3, projection=hmi_smap)
ax6 = fig.add_subplot(2, 3, 6, projection=aia_304_smap)


norm = mcolors.Normalize(vmin=-800, vmax=1000)
contours = aia_1600_smap.contour(700 * u.DN)
for contour in contours:
    ax5.plot_coord(contour, color=smap(4), linewidth=3)

hmi_smap.plot(axes=ax5, norm=norm)
aia_304_smap.plot(axes=ax6, vmin=0, vmax=2000)




ax5.tick_params(labelsize=35,length=7,width=2)
ax5.set_xlabel(' ', fontsize=25)  # 设置x轴标签
ax5.set_ylabel(' ', fontsize=35)  # 设置y轴标签
ax5.text(0.13 ,1.05, 'HMI Mag. 2012-08-31 18:59:07',transform=ax5.transAxes,color='black',fontsize=35)
ax5.set_title(' ', fontsize=25)
ax5.text(0.0 ,1.05, r'$(g)$',transform=ax5.transAxes,color='black',fontsize=40)

ax6.tick_params(labelsize=35,length=7,width=2)
ax6.set_xlabel(ax6.get_xlabel(), fontsize=35)  # 设置x轴标签
ax6.set_ylabel(' ', fontsize=35)  # 设置y轴标签
ax6.text(0.13 ,1.05, '{}'.format(ax6.get_title()),transform=ax6.transAxes,color='black',fontsize=35)
ax6.set_title(' ', fontsize=25)
 # 设置标题

ax6.text(0.0 ,1.05, r'$(h)$',transform=ax6.transAxes,color='black',fontsize=40)
'''ax6.text(0.13 ,-0.3,'LASCO C3 Running Difference',transform=ax6.transAxes,color='black',fontsize=35)'''
ax6.text(0.0 ,-0.3, r'$(i)$',transform=ax6.transAxes,color='black',fontsize=40)
# 将角秒坐标转换为数据坐标系
xy = SkyCoord(-700 * u.arcsec, -350 * u.arcsec, frame=hmi_smap.coordinate_frame)
xy_data = hmi_smap.world_to_pixel(xy)
xytext = SkyCoord(-740 * u.arcsec, -400 * u.arcsec, frame=hmi_smap.coordinate_frame)
xytext_data = hmi_smap.world_to_pixel(xytext)

xy_data = (xy_data.x.value, xy_data.y.value)
xytext_data = (xytext_data.x.value, xytext_data.y.value)

ax5.annotate('$Ribbons$', xy=xy_data, xytext=xytext_data, fontsize=40, color=smap(4),
             arrowprops=dict(color=smap(4), arrowstyle='simple', lw=0.5))
xy4 = SkyCoord(-650 * u.arcsec, -330 * u.arcsec, frame=hmi_smap.coordinate_frame)
xy4_data = hmi_smap.world_to_pixel(xy4)
xy4_data = (xy4_data.x.value, xy4_data.y.value)
ax5.annotate('$AR11562$', xy=xy4_data,fontsize=40, color=tmap(8))
xy2 = SkyCoord(-670 * u.arcsec, -450 * u.arcsec, frame=hmi_smap.coordinate_frame)
xy2_data = hmi_smap.world_to_pixel(xy2)
xy2_data = (xy2_data.x.value, xy2_data.y.value)
xy2text = SkyCoord(-720 * u.arcsec, -405 * u.arcsec, frame=hmi_smap.coordinate_frame)
xy2text_data = hmi_smap.world_to_pixel(xy2text)
xy2text_data = (xy2text_data.x.value, xy2text_data.y.value)
ax5.annotate(' ', xy=xy2_data, xytext=xy2text_data, fontsize=40, color=amap(4),
             arrowprops=dict(color=smap(4), arrowstyle='simple', lw=0.5))
center_coord1 = SkyCoord(-620 * u.arcsec, -350 * u.arcsec, frame=hmi_smap.coordinate_frame)
width1 = 120 * u.arcsec
height1 = 80 * u.arcsec
offset_frame = SkyOffsetFrame(origin=center_coord1)
rectangle1 = SkyCoord(lon=[-1/2, 1/2] * width1, lat=[-1/2, 1/2] * height1, frame=offset_frame)
hmi_smap.draw_quadrangle(
    rectangle1,
    axes=ax5,
    edgecolor=tmap(8),
    linestyle="--",
    linewidth=4,
    alpha=0.4
)



xy3 = SkyCoord(-710 * u.arcsec, -470 * u.arcsec, frame=hmi_smap.coordinate_frame)
xy3_data = hmi_smap.world_to_pixel(xy3)
xy3_data = (xy3_data.x.value, xy3_data.y.value)
xy3text = SkyCoord(-750 * u.arcsec, -400 * u.arcsec, frame=hmi_smap.coordinate_frame)
xy3text_data = hmi_smap.world_to_pixel(xy3text)
xy3text_data = (xy3text_data.x.value, xy3text_data.y.value)
ax6.annotate('$Filament$', xy=xy3_data, xytext=xy3text_data, fontsize=40, color=smap(6),
             arrowprops=dict(color=smap(6), arrowstyle='simple', lw=0.5))
ax5.grid(False)
ax6.grid(False)


'''image_paths = [
"/Users/duan/Desktop/sep/Single.png",
"/Users/duan/Desktop/sep/Multiple.png",
"/Users/duan/Desktop/sep/Outside.png",
]
img1 = mpimg.imread(image_paths[0])
img2 = mpimg.imread(image_paths[1])
img3 = mpimg.imread(image_paths[2])

ax7= fig.add_subplot(3, 3, 7)
ax8= fig.add_subplot(3, 3, 8)
ax9= fig.add_subplot(3, 3, 9)


ax7.imshow(img1)
ax7.axis('off')

ax8.imshow(img2)
ax8.axis('off')

ax9.imshow(img3)
ax9.axis('off')

ax1.text(0.12, 1.2, 'Multiple ARs', fontsize=70,transform=ax1.transAxes,color='black')
ax2.text(0.2, 1.2, 'Single AR', fontsize=70,transform=ax2.transAxes,color='black')
ax5.text(0.08, 1.2, 'Outside of ARs', fontsize=70,transform=ax5.transAxes,color='black')'''
plt.subplots_adjust(wspace=0.2, hspace=-0.2)
plt.show()