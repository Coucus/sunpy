import matplotlib.pyplot as plt
import astropy.units as u
from astropy.io import fits
import sunpy.data.sample
import numpy as np
import astropy.units as u
from astropy.coordinates import SkyCoord

from sunpy.map import Map
from sunpy.map.maputils import all_coordinates_from_map
import sunpy.map
import matplotlib.colors as colors

m_seq = sunpy.map.Map(['/Users/duan/Desktop/Pythonwork/Sunpy/sample/C3-0.fts',
'/Users/duan/Desktop/Pythonwork/Sunpy/sample/C3-1.fts',
'/Users/duan/Desktop/Pythonwork/Sunpy/sample/C3-2.fts',
'/Users/duan/Desktop/Pythonwork/Sunpy/sample/C3-3.fts',
'/Users/duan/Desktop/Pythonwork/Sunpy/sample/C3-4.fts',
'/Users/duan/Desktop/Pythonwork/Sunpy/sample/C3-5.fts'
], sequence=True)
fig = plt.figure(figsize=(25, 25))
m_seq_running = sunpy.map.Map(
    [m - prev_m.quantity for m, prev_m in zip(m_seq[1:], m_seq[:-1])],
    sequence=True
)
pixel_coords = all_coordinates_from_map(m_seq[2])
solar_center = SkyCoord(0*u.deg, 0*u.deg, frame=m_seq_running[3].coordinate_frame)
pixel_radii = np.sqrt((pixel_coords.Tx-solar_center.Tx)**2 +
                      (pixel_coords.Ty-solar_center.Ty)**2)
mask_inner = pixel_radii < m_seq_running[3].rsun_obs*3.4
mask_outer = pixel_radii > m_seq_running[3].rsun_obs*30
final_mask = mask_inner + mask_outer
masked_lasco = Map(m_seq_running[3].data, m_seq_running[3].meta, mask=final_mask)
ax = fig.add_subplot(projection=masked_lasco)
occult_colormap = plt.get_cmap('Greys_r')
occult_colormap.set_bad('grey')
masked_lasco.plot(axes=ax, norm=colors.Normalize(vmin=-200, vmax=200),cmap=occult_colormap)
ax.tick_params(labelsize=25)
ax.set_xlabel(ax.get_xlabel(), fontsize=25)  # 设置x轴标签
ax.set_ylabel(ax.get_ylabel(), fontsize=25)  # 设置y轴标签
ax.set_title(ax.get_title(), fontsize=25)
ax.text(0.01 ,1.01, r'$(d)$',transform=ax.transAxes,color='black',fontsize=30)
masked_lasco.draw_limb()
plt.show()