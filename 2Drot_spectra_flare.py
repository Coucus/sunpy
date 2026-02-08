import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import matplotlib as mpl
import scipy.stats as stats
cmap = mpl.cm.get_cmap("viridis", 10)
smap = mpl.cm.get_cmap("spring",10)
amap=mpl.cm.get_cmap("RdBu",10)
tmap=mpl.cm.get_cmap("terrain",10)
# 读取Excel文件
file_path = '/Users/duan/Desktop/sep/class_c.xlsx'
data = pd.read_excel(file_path)
channel=[14.5,18,22.5,28.5,36,45,57,72,90,115]
x_errors = [1.5,2,2.5,3.5,4,5,7,8,10,15]
plt.figure(figsize=(15, 10))
ax1 = plt.subplot(1, 3, 1)
ax2 = plt.subplot(1, 3, 2)
ax3 = plt.subplot(1, 3, 3)
# 查看数据的前几行

alpha_array1=[]
cut_array1=[]

for i in range(0, 5):
   row_index = i  # 第一行的索引
   start_column_index = 3  # 从第3列开始

# 获取第一行的数据，从第3列开始
   row_data = data.iloc[row_index, start_column_index:-7]

# 获取对应的列名作为x轴标签
   columns = data.columns[start_column_index:-7]
   valid_data = row_data[row_data.notna()]
   valid_columns = columns[row_data.notna()]
   valid_data = valid_data.astype(float)

   coefficients_alpha = np.polyfit(np.log10(channel[0:len(valid_columns)]),np.log10(valid_data.values), 1)
   polynomial = np.poly1d(coefficients_alpha)

   alpha_array1.append(coefficients_alpha[0])
   cut_array1.append(coefficients_alpha[1])
   x_fit = np.linspace(np.log10(10), np.log10(120), 100)
   y_fit = polynomial(x_fit)
   ax1.plot(10**x_fit, 10 ** y_fit, color=cmap(5), linestyle='solid', alpha=0.08, linewidth=3)
   ax1.errorbar(channel[0:len(valid_columns)],valid_data.values,xerr=x_errors[0:len(valid_columns)], color=cmap(5), alpha=0.08,fmt='o',capsize=5)
   ax1.grid(alpha=0.2)
ax1.set_xlabel('Proton Energy [Mev]', fontsize=15)
alpha_array1=np.array(alpha_array1)
print(len(alpha_array1))
print(alpha_array1.mean())
cut_array1=np.array(cut_array1)
ax1.plot(10**x_fit,10**(x_fit*alpha_array1.mean()+cut_array1.mean()),color=cmap(5),alpha=1,linewidth=3,label='C-class Mean')
ax1.text(0.4,0.9,r'$\alpha$={:.2f}~{:.2f}'.format(alpha_array1.min(),alpha_array1.max()),transform=ax1.transAxes,fontsize=18,color=cmap(5))
ax1.text(0.4,0.8,r'$\alpha_{Mean}$=3.38',transform=ax1.transAxes,fontsize=18,color=cmap(5))
ax1.set_ylabel(r'Intensity [$MeV^{-1}\ cm^{-2}\ s^{-1}\ sr^{-1}$]', fontsize=15)
ax1.set_ylim(10e-5,50)
ax1.legend(fontsize=15,loc='lower left')
ax1.set_xscale('log')
ax1.set_yscale('log')

file_path = '/Users/duan/Desktop/sep/class_m.xlsx'
data = pd.read_excel(file_path)
alpha_array2=[]
cut_array2=[]

for i in range(0, 22):
   row_index = i  # 第一行的索引
   start_column_index = 3  # 从第3列开始

# 获取第一行的数据，从第3列开始
   row_data = data.iloc[row_index, start_column_index:-7]

# 获取对应的列名作为x轴标签
   columns = data.columns[start_column_index:-7]
   valid_data = row_data[row_data.notna()]
   valid_columns = columns[row_data.notna()]
   valid_data = valid_data.astype(float)
   coefficients_alpha = np.polyfit(np.log10(channel[0:len(valid_columns)]),np.log10(valid_data.values), 1)
   polynomial = np.poly1d(coefficients_alpha)
   alpha_array2.append(coefficients_alpha[0])
   cut_array2.append(coefficients_alpha[1])
   x_fit = np.linspace(np.log10(10), np.log10(120), 100)
   y_fit = polynomial(x_fit)
   ax2.plot(10**x_fit, 10 ** y_fit, color=cmap(3), linestyle='solid', alpha=0.08, linewidth=3)
   ax2.errorbar(channel[0:len(valid_columns)],valid_data.values,xerr=x_errors[0:len(valid_columns)], color=cmap(3), alpha=0.08,fmt='o',capsize=5)
   ax2.grid(alpha=0.2)
ax2.set_xlabel('Proton Energy [Mev]', fontsize=15)
alpha_array2=np.array(alpha_array2)
cut_array2=np.array(cut_array2)
ax2.plot(10**x_fit,10**(x_fit*alpha_array2.mean()+cut_array2.mean()),color=cmap(3),alpha=1,linewidth=3,label='M-class Mean')
ax2.text(0.4,0.9,r'$\alpha$={:.2f}~{:.2f}'.format(alpha_array2.min(),alpha_array2.max()),transform=ax2.transAxes,fontsize=18,color=cmap(3))
print(alpha_array2.mean())
ax2.text(0.4,0.8,r'$\alpha_{Mean}$=-3.52',transform=ax2.transAxes,fontsize=18,color=cmap(3))
#ax2.set_ylabel('Intensity [MeV/cm^2/s/sr]', fontsize=15)
ax2.set_ylim(10e-5,50)
print(len(alpha_array2))
ax2.legend(fontsize=15,loc='lower left')
ax2.set_xscale('log')
ax2.set_yscale('log')



file_path = '/Users/duan/Desktop/sep/class_x.xlsx'
data = pd.read_excel(file_path)
alpha_array3=[]
cut_array3=[]

for i in range(0, 12):
   row_index = i  # 第一行的索引
   start_column_index = 3  # 从第3列开始

# 获取第一行的数据，从第3列开始
   row_data = data.iloc[row_index, start_column_index:-7]

# 获取对应的列名作为x轴标签
   columns = data.columns[start_column_index:-7]
   valid_data = row_data[row_data.notna()]
   valid_columns = columns[row_data.notna()]
   valid_data = valid_data.astype(float)

   coefficients_alpha = np.polyfit(np.log10(channel[0:len(valid_columns)]),np.log10(valid_data.values), 1)
   polynomial = np.poly1d(coefficients_alpha)
   alpha_array3.append(coefficients_alpha[0])
   cut_array3.append(coefficients_alpha[1])
   x_fit = np.linspace(np.log10(10), np.log10(120), 100)
   y_fit = polynomial(x_fit)
   ax3.plot(10**x_fit, 10 ** y_fit, color=cmap(1), linestyle='solid', alpha=0.08, linewidth=3)
   ax3.errorbar(channel[0:len(valid_columns)],valid_data.values,xerr=x_errors[0:len(valid_columns)], color=cmap(1), alpha=0.08,fmt='o',capsize=5)
   ax3.grid(alpha=0.2)
ax3.set_xlabel('Proton Energy [Mev]', fontsize=15)
alpha_array3=np.array(alpha_array3)
cut_array3=np.array(cut_array3)
ax3.plot(10**x_fit,10**(x_fit*alpha_array3.mean()+cut_array3.mean()),color=cmap(1),alpha=1,linewidth=3,label='X-class Mean')
ax3.text(0.4,0.9,r'$\alpha$={:.2f}~{:.2f}'.format(alpha_array3.min(),alpha_array3.max()),transform=ax3.transAxes,fontsize=18,color=cmap(1))
print(alpha_array3.mean())
print(len(alpha_array3))
ax3.text(0.4,0.8,r'$\alpha_{Mean}$=3.87',transform=ax3.transAxes,fontsize=18,color=cmap(1))
#ax3.set_ylabel('Intensity [MeV/cm^2/s/sr]', fontsize=15)
ax3.set_ylim(10e-5,50)
ax3.legend(fontsize=15,loc='lower left')
ax3.set_xscale('log')
ax3.set_yscale('log')
F_statistic, p_value = stats.f_oneway(alpha_array1,alpha_array2, alpha_array3)
print(alpha_array1,alpha_array2,alpha_array3)
# 打印结果
print(f"F统计量: {F_statistic}")
print(f"p值: {p_value}")

# 判断显著性
alpha = 0.05
if p_value < alpha:
    print("拒绝原假设，至少有一组的均值显著不同。")
else:
    print("不能拒绝原假设，各组均值没有显著差异。")
# 显示图表
plt.show()