import pyspedas
from pyspedas import tplot
epi_vars = pyspedas.projects.psp.epi(trange=['2025-1-18', '2025-1-19'], datatype='summary', level='l2', time_clip=True)
print(epi_vars)
tplot(['psp_isois_HET_A_Electrons_Rate_TS'])