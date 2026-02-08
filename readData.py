from astropy.io import fits
import matplotlib.pyplot as plt


# 打开FITS文件
Br = fits.open('/Users/duan/Desktop/数据/SunPython/JSOC_20241103_000348/hmi.sharp_cea_720s.377.20110213_164800_TAI.Br.fits')
Bp = fits.open('/Users/duan/Desktop/数据/SunPython/JSOC_20241103_000348/hmi.sharp_cea_720s.377.20110213_164800_TAI.Bp.fits')
Bt = fits.open('/Users/duan/Desktop/数据/SunPython/JSOC_20241103_000348/hmi.sharp_cea_720s.377.20110213_164800_TAI.Bt.fits')
data_r=Br[1].data
data_p=Bp[1].data
data_t=Bt[1].data
print(Br[1].header)
plt.imshow(data_r, cmap='grey')  # 使用灰度颜色图
plt.colorbar()  # 显示颜色条
plt.show()
# 现在你可以访问数据和头部信息
