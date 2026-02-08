'''from sunpy.net import Fido, attrs as a
import astropy.units as u
result=Fido.search(a.Time('2026-01-18 17:00:00.000', '2026-01-18 20:00:00.000'), a.Instrument.aia,
            a.Wavelength(1600*u.angstrom))
print(result)
downloaded_files = Fido.fetch(result,path='/Users/duan/Desktop/数据/AIA20260118')'''
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from matplotlib.colors import LogNorm
from multiprocessing import Pool, cpu_count
import matplotlib.animation as anim
import astropy.units as u
import matplotlib.animation as animation
from astropy.coordinates import SkyCoord
from astropy.visualization import ImageNormalize, SqrtStretch
import os
import sunpy.map
from sunpy.map import Map
from sunpy.coordinates import propagate_with_solar_surface
from sunpy.net import Fido
from sunpy.net import attrs as a
data_dir = "/Users/duan/Desktop/数据/1600"

N_CORES = min(cpu_count(), 24)
aia_files = [os.path.join(data_dir, f) for f in os.listdir(data_dir)
            if f.lower().endswith('.fits')]
# 创建地图序列

aia_sequence = sunpy.map.Map(aia_files,sequence=True)
#fig = plt.figure(figsize = (5,5),dpi=200)
norm= mcolors.Normalize(vmin=0, vmax=200)

#ax = fig.add_subplot(projection=aia_sequence[0])
#ani = aia_sequence.plot(axes=ax, norm=norm)
#sunpy.visualization.animator.MapSequenceAnimator(aia_sequence,interval=20)

#orner = SkyCoord(Tx=-650*u.arcsec, Ty=-350*u.arcsec, frame=aia_sequence[0].coordinate_frame)
#aia_1600_smap = aia_sequence[0].submap(corner, width=1600*u.arcsec, height=1600*u.arcsec)
aia_1600_smap = sunpy.map.Map(aia_sequence[0])
with propagate_with_solar_surface():
    aia_sequence_aligned = sunpy.map.Map(
        [m.reproject_to(aia_1600_smap.wcs,preserve_date_obs=True) for m in aia_sequence],
        sequence=True,)

for m in aia_sequence_aligned:
    m.plot_settings['norm'] = norm
    m.plot_settings['cmap'] = 'sdoaia1600'
#ax = fig.add_subplot(projection=aia_sequence_aligned[0])
#ani = aia_sequence_aligned.plot(axes=ax, cmap='sdoaia1600', norm=norm)
fig = plt.figure(figsize=(5, 5))  # 宽度 8 英寸，高度 8 英寸，分辨率 200
animator = sunpy.visualization.animator.MapSequenceAnimator(aia_sequence_aligned,fig=fig,interval=30)
#ax = fig.add_subplot(projection=aia_sequence_aligned[0])
#ani = aia_sequence_aligned.plot(axes=ax, cmap='sdoaia1600', norm=norm)
plt.show()
