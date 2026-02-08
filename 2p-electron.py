import pyspedas
from pyspedas import tplot
import pytplot
import numpy as np
epam_vars = pyspedas.projects.ace.epam(trange=['2026-01-07/00:00:00', '2026-01-07/16:00:00'],datatype='h1',time_clip=True)
tplot(['DE1','DE2','DE3','DE4'])
max_vals = []
for ch in ['DE1', 'DE2', 'DE3', 'DE4']:
    arr = pytplot.data_quants[ch].values
    max_vals.append(np.nanmax(arr))   # 自动忽略 nan

print('各通道峰值：', max_vals)