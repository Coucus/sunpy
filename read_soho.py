'''import pandas as pd
import matplotlib.pyplot as plt
with open('/Users/duan/Desktop/eph_2010_225_00_2010_228_00_30_1725532643.dat', 'r') as file:
    lines = file.readlines()
    first_data_line = 0
    for i, line in enumerate(lines):
        if line.strip() != 'julian date' in line.lower():  # 假设数据开始前有一个空行或特定字符串
            first_data_line = i + 1
            break
df = pd.read_csv('/Users/duan/Desktop/eph_2010_225_00_2010_228_00_30_1725532643.dat', sep='\s+', skiprows=first_data_line-1,header=1)
fig=plt.figure()
print(df)
plt.plot(df.iloc[:,2],df.iloc[:,8])
plt.show()'''
import pyspedas
import pytplot
from pytplot import tplot
import matplotlib.pyplot as plt
from scipy.stats import linregress
import math
import numpy as np
# 获取数据

erne_vars = pyspedas.soho.erne(trange=['2026-01-07/00:00:00', '2026-01-07/12:00:00'],datatype='hed_l2-1min', time_clip=True)
print(erne_vars)
# 假设你已经有了一个名为 'my_excel_file.xlsx' 的 Excel 文件
'''file_name = '/Users/duan/Desktop/sep/class_x.xlsx'
sheet_name = 'Sheet1'  # 你想要写入的工作表名称

# 加载现有的 Excel 文件
wb = load_workbook(filename=file_name)
ws = wb[sheet_name]'''

# 获取 pytplot.data_quants['PH'].values 数据
# 并且你有10个通道的数据
'''for i in range(10):
    max_value = pytplot.data_quants['PH'].values[:, i].max()
    print(max_value)
    # 将数据写入第二行的第 i+1 列，因为列索引从 1 开始
    ws[f'{chr(68+i)}15'] = max_value

# 保存 Excel 文件
print('sucessful load')
wb.save(file_name)'''
Mev14_5=pytplot.data_quants['PH'].values[:,0]
Mev18=pytplot.data_quants['PH'].values[:,1]
Mev22_5=pytplot.data_quants['PH'].values[:,2]
Mev28_5=pytplot.data_quants['PH'].values[:,3]
Mev36=pytplot.data_quants['PH'].values[:,4]
Mev45=pytplot.data_quants['PH'].values[:,5]
Mev57=pytplot.data_quants['PH'].values[:,6]
Mev72=pytplot.data_quants['PH'].values[:,7]
Mev90=pytplot.data_quants['PH'].values[:,8]
Mev115=pytplot.data_quants['PH'].values[:,9]

time=pytplot.data_quants['PH'].coords['time'].values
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
def find_onset(arr, target,k):
    for i in range(len(arr)):
        S[i]=max(0,arr[i]-k+S[i-1])
        if S[i] >= target:
            alert.append(i)
        if S[i] < target:
            alert.clear()
        if len(alert)>100:
            return(alert[0])
onset=[]
mean_14_5=np.mean(Mev14_5[0:100])
std_14_5=np.std(Mev14_5[0:100])
k=(3*std_14_5)/(math.log(mean_14_5+3*std_14_5)-math.log(mean_14_5))
alert=[]
S=np.zeros(1080)


onset.append(find_onset(Mev14_5, k,47*std_14_5))

mean_18=np.mean(Mev18[0:100])
std_18=np.std(Mev18[0:100])
k=(3*std_18)/(math.log(mean_18+3*std_18)-math.log(mean_18))
alert=[]
print((3*std_14_5+mean_14_5)/k,mean_14_5/k)
S=np.zeros(1080)
onset.append(find_onset(Mev18, k,40*std_18))

mean_22_5=np.mean(Mev22_5[0:100])
std_22_5=np.std(Mev22_5[0:100])
k=(3*std_22_5)/(math.log(mean_22_5+3*std_22_5)-math.log(mean_22_5))
alert=[]
S=np.zeros(1080)
onset.append(find_onset(Mev22_5, k,40*std_22_5))
mean_28_5=np.mean(Mev28_5[0:100])
std_28_5=np.std(Mev28_5[0:100])
k=(3*std_28_5)/(math.log(mean_28_5+3*std_28_5)-math.log(mean_28_5))
alert=[]
print(k)
S=np.zeros(1080)
onset.append(find_onset(Mev28_5, k,25*std_28_5))

mean_36=np.mean(Mev36[0:200])
std_36=np.std(Mev36[0:200])
k=(2*std_36)/(math.log(mean_36+2*std_36)-math.log(mean_36))
alert=[]
print(k)
S=np.zeros(1080)
onset.append(find_onset(Mev36, k,20*std_36))

mean_45=np.mean(Mev45[0:200])
std_45=np.std(Mev45[0:200])
k=(2*std_45)/(math.log(mean_45+2*std_45)-math.log(mean_45))
alert=[]
print(k)
S=np.zeros(1080)
onset.append(find_onset(Mev45, k,20*std_45))
'''mean_57=np.mean(Mev57[0:200])
std_57=np.std(Mev57[0:200])
k=(2*std_57)/(math.log(mean_57+2*std_57)-math.log(mean_57))
alert=[]
print(k)
S=np.zeros(1080)
onset.append(find_onset(Mev57, k,3*std_57))

mean_72=np.mean(Mev72[0:200])
std_72=np.std(Mev72[0:200])
k=(2*std_72)/(math.log(mean_72+2*std_72)-math.log(mean_72))
alert=[]
print(k)
S=np.zeros(1080)
onset.append(find_onset(Mev72, k,3*std_72))
mean_90=np.mean(Mev90[0:200])
std_90=np.std(Mev90[0:200])
k=(2*std_90)/(math.log(mean_90+2*std_90)-math.log(mean_90))
alert=[]
print(k)
S=np.zeros(1080)
onset.append(find_onset(Mev90, k,0.2*std_90))

mean_115=np.mean(Mev115[0:200])
std_115=np.std(Mev115[0:200])
k=(2*std_115)/(math.log(mean_115+2*std_115)-math.log(mean_115))
alert=[]
print(k)
S=np.zeros(1080)
onset.append(find_onset(Mev115,k,0.2*std_115))'''
print(onset)
chanel_v=[5.75,5.18,4.64,4.15,3.71,3.34]
#chanel_v=[4.64,4.15,3.71,3.34,3,2.7]
#chanel_v=[3.71,3.34,3,2.7,2.44,2.17]
chanel_v=np.array(chanel_v)
onset=np.array(onset)
slope, intercept, r_value, p_value, std_err = linregress(chanel_v, onset)

# 输出拟合参数
print(f"拟合直线方程: y = {slope:.4f} * x + {intercept:.4f}")
print(f"相关系数 R² = {r_value**2:.4f}")  # 越接近1越好
n = len(chanel_v)
sigma_intercept = std_err * np.sqrt(np.sum(chanel_v**2) / n)
print(f"截距的标准误差: {sigma_intercept:.4f} (min)")
# 计算拟合的 y 值
y_fit = slope * chanel_v + intercept

# 画图
plt.scatter(chanel_v, onset, color='black', label='orginal')
plt.plot(chanel_v, y_fit, color='deepskyblue', label=f'fit: y = {slope:.2f}x + {intercept:.2f}')
plt.xlabel('c/v')
plt.ylabel('Time(Min)')
plt.title('VDA')
plt.legend()
plt.grid(True,alpha=0.3)
plt.show()