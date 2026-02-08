import pyspedas
import pytplot
import numpy as np
from pytplot import tplot
from datetime import datetime, timedelta
from openpyxl import load_workbook

# 获取数据
erne_vars = pyspedas.soho.erne(trange=['2012-09-01/00:00:00', '2012-09-02/12:00:00'], datatype='hed_l2-1min', time_clip=True)

# 获取时间数组和数据
time = pytplot.data_quants['PH'].coords['time'].values
Mev14_5 = pytplot.data_quants['PH'].values[:, 0]
Mev18 = pytplot.data_quants['PH'].values[:, 1]
Mev22_5 = pytplot.data_quants['PH'].values[:, 2]
Mev28_5 = pytplot.data_quants['PH'].values[:, 3]
Mev36 = pytplot.data_quants['PH'].values[:, 4]
Mev45 = pytplot.data_quants['PH'].values[:, 5]
Mev57 = pytplot.data_quants['PH'].values[:, 6]
Mev72 = pytplot.data_quants['PH'].values[:, 7]
Mev90 = pytplot.data_quants['PH'].values[:, 8]
Mev115 = pytplot.data_quants['PH'].values[:, 9]
pytplot.store_data("Mev14_5", data={'x':time, 'y':Mev14_5})
pytplot.store_data("Mev18", data={'x':time, 'y':Mev18})
pytplot.store_data("Mev22_5", data={'x':time, 'y':Mev22_5})
pytplot.store_data("Mev28_5", data={'x':time, 'y':Mev28_5})
pytplot.store_data("Mev36", data={'x':time, 'y':Mev36})
pytplot.store_data("Mev45", data={'x':time, 'y':Mev45})
pytplot.store_data("Mev57", data={'x':time, 'y':Mev57})
pytplot.store_data("Mev72", data={'x':time, 'y':Mev72})
pytplot.store_data("Mev90", data={'x':time, 'y':Mev90})
pytplot.store_data("Mev115", data={'x':time, 'y':Mev115})
tplot(['Mev14_5','Mev18','Mev22_5','Mev28_5','Mev36','Mev45','Mev57','Mev72','Mev90','Mev115'])
tplot(['PH'])
# 将 numpy.datetime64 转换为 datetime 对象
time_datetime = np.array([t.astype('M8[ms]').astype('O') for t in time])

# 定义时间范围
start_time = datetime.strptime('2012-09-02 08:20:00', '%Y-%m-%d %H:%M:%S')
end_time = start_time + timedelta(hours=1)

# 筛选时间范围内的数据
mask = (time_datetime >= start_time) & (time_datetime < end_time)
time_selected = time_datetime[mask]
Mev14_5_selected = Mev14_5[mask]
Mev18_selected = Mev18[mask]
Mev22_5_selected = Mev22_5[mask]
Mev28_5_selected = Mev28_5[mask]
Mev36_selected = Mev36[mask]
Mev45_selected = Mev45[mask]
Mev57_selected = Mev57[mask]
Mev72_selected = Mev72[mask]
Mev90_selected = Mev90[mask]
Mev115_selected = Mev115[mask]

# 计算每个能段的积分值（假设时间间隔为 1 分钟）
time_interval = 1  # 分钟
integral_Mev14_5 = np.sum(Mev14_5_selected) * time_interval
integral_Mev18 = np.sum(Mev18_selected) * time_interval
integral_Mev22_5 = np.sum(Mev22_5_selected) * time_interval
integral_Mev28_5 = np.sum(Mev28_5_selected) * time_interval
integral_Mev36 = np.sum(Mev36_selected) * time_interval
integral_Mev45 = np.sum(Mev45_selected) * time_interval
integral_Mev57 = np.sum(Mev57_selected) * time_interval
integral_Mev72 = np.sum(Mev72_selected) * time_interval
integral_Mev90 = np.sum(Mev90_selected) * time_interval
integral_Mev115 = np.sum(Mev115_selected) * time_interval

# 打印积分值
print(f"Integral Mev14_5: {integral_Mev14_5}")
print(f"Integral Mev18: {integral_Mev18}")
print(f"Integral Mev22_5: {integral_Mev22_5}")
print(f"Integral Mev28_5: {integral_Mev28_5}")
print(f"Integral Mev36: {integral_Mev36}")
print(f"Integral Mev45: {integral_Mev45}")
print(f"Integral Mev57: {integral_Mev57}")
print(f"Integral Mev72: {integral_Mev72}")
print(f"Integral Mev90: {integral_Mev90}")
print(f"Integral Mev115: {integral_Mev115}")

# 将积分值写入 Excel 文件
file_name = '/Users/duan/Desktop/Integrated-Outside.xlsx'
sheet_name = 'Sheet1'

# 加载工作簿和工作表
try:
    workbook = load_workbook(file_name)
    sheet = workbook[sheet_name]
except FileNotFoundError:
    print(f"文件 {file_name} 不存在，将创建一个新的工作簿和工作表。")
    from openpyxl import Workbook
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = sheet_name

# 写入积分值到指定位置（第二行从第三列开始）
integrals = [integral_Mev14_5, integral_Mev18, integral_Mev22_5, integral_Mev28_5, integral_Mev36, integral_Mev45, integral_Mev57, integral_Mev72, integral_Mev90, integral_Mev115]
for col, value in enumerate(integrals, start=4):  # 从第三列开始
    sheet.cell(row=13, column=col, value=value)

# 保存工作簿
workbook.save(file_name)
print(f"积分值已成功写入 {file_name} 的 {sheet_name} 工作表中。")

