import pyspedas
import pytplot
from pytplot import tplot
from openpyxl import load_workbook
# 获取数据

erne_vars = pyspedas.soho.erne(trange=['2012-07-12/18:00:00', '2012-07-13/00:00:00'],datatype='led_l2-1min', time_clip=True)

# 假设你已经有了一个名为 'my_excel_file.xlsx' 的 Excel 文件
file_name = '/Users/duan/Desktop/数据/Single-led.xlsx'
sheet_name = 'Sheet1'  # 你想要写入的工作表名称

# 加载现有的 Excel 文件
wb = load_workbook(filename=file_name)
ws = wb[sheet_name]

# 获取 pytplot.data_quants['PH'].values 数据
# 并且你有10个通道的数据
for i in range(10):
    max_value = pytplot.data_quants['PL'].values[:, i].max()
    print(max_value)
    # 将数据写入第二行的第 i+1 列，因为列索引从 1 开始
    ws[f'{chr(68+i)}11'] = max_value

# 保存 Excel 文件
print('sucessful load')
wb.save(file_name)
Mev1_5=pytplot.data_quants['PL'].values[:,0]
Mev1_8=pytplot.data_quants['PL'].values[:,1]
Mev2_25=pytplot.data_quants['PL'].values[:,2]
Mev2_85=pytplot.data_quants['PL'].values[:,3]
Mev3_6=pytplot.data_quants['PL'].values[:,4]
Mev4_5=pytplot.data_quants['PL'].values[:,5]
Mev5_7=pytplot.data_quants['PL'].values[:,6]
Mev7_2=pytplot.data_quants['PL'].values[:,7]
Mev9_0=pytplot.data_quants['PL'].values[:,8]
Mev11_5=pytplot.data_quants['PL'].values[:,9]
time=pytplot.data_quants['PL'].coords['time'].values
time=pytplot.data_quants['PL'].coords['time'].values
pytplot.store_data("Mev14_5", data={'x':time, 'y':Mev1_5})
pytplot.store_data("Mev18", data={'x':time, 'y':Mev1_8})
pytplot.store_data("Mev22_5", data={'x':time, 'y':Mev2_25})
pytplot.store_data("Mev28_5", data={'x':time, 'y':Mev2_85})
pytplot.store_data("Mev36", data={'x':time, 'y':Mev3_6})
pytplot.store_data("Mev45", data={'x':time, 'y':Mev4_5})
pytplot.store_data("Mev57", data={'x':time, 'y':Mev5_7})
pytplot.store_data("Mev72", data={'x':time, 'y':Mev7_2})
pytplot.store_data("Mev90", data={'x':time, 'y':Mev9_0})
pytplot.store_data("Mev115", data={'x':time, 'y':Mev11_5})

tplot(['Mev14_5','Mev18','Mev22_5','Mev28_5','Mev36','Mev45','Mev57','Mev72','Mev90','Mev115'])
tplot(['PL'])