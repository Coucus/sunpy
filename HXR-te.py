from sunpy.net import Fido, attrs as a
import sunpy.timeseries
import sunpy.map
import astropy.units as u
import matplotlib.pyplot as plt
import matplotlib as mpl
from astropy.coordinates import SkyCoord
import matplotlib.colors as mcolors
from astropy.io import fits
import numpy as np
cmap = mpl.cm.get_cmap("viridis", 10)
smap = mpl.cm.get_cmap("spring", 10)
amap = mpl.cm.get_cmap("cool", 15)
tmap = mpl.cm.get_cmap("winter", 10)

aia_1600 = sunpy.map.Map('/Users/duan/Desktop/aia.lev1.1600A_2024_09_23T10_03_26.13Z.image_lev1.fits')
corner = SkyCoord(Tx=825*u.arcsec, Ty=-345*u.arcsec, frame=aia_1600.coordinate_frame)
aia_1600_smap = aia_1600.submap(corner, width=70*u.arcsec, height=75*u.arcsec)
fig=plt.figure(figsize=(8,8))
HXI_file='/Users/duan/Desktop/hxi_imgcube_01e01t_20240923_100329_HXI_CLEAN.fits'
HXI_map = sunpy.map.Map(HXI_file)
norm = mcolors.Normalize(vmin=-20, vmax=1600)
ax1 = fig.add_subplot(projection=aia_1600_smap)
aia_1600_smap.plot(axes=ax1, norm=norm)
print("=== HXI 数据基本信息 ===")
print(f"数据形状: {HXI_map.data.shape}")
print(f"数据单位: {HXI_map.unit}")
print(f"数据类型: {HXI_map.data.dtype}")

# 2. 打印统计信息
print("\n=== 数据统计信息 ===")
print(f"最小值: {HXI_map.min()}")
print(f"最大值: {HXI_map.max()}")
print(f"平均值: {HXI_map.mean()}")
print(f"标准差: {HXI_map.std()}")
HXI_map.draw_contours(axes=ax1,levels=[1,2,5,7,]* HXI_map.unit,colors=smap(1),
    linewidths=3,alpha=0.6      # 线宽
)
ax1.text(0.6,0.05,'HXI 13.0-20.0 Kev',transform=ax1.transAxes,color=smap(1),fontsize=15)
ax1.grid(False)
plt.show()
