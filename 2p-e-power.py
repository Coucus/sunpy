import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import matplotlib as mpl
import scipy.stats as stats
from scipy.stats import pearsonr

cmap = mpl.cm.get_cmap("viridis", 10)
smap = mpl.cm.get_cmap("spring",10)
amap=mpl.cm.get_cmap("RdBu",10)
tmap=mpl.cm.get_cmap("terrain",10)
# 读取Excel文件
file_path = '/Users/duan/Desktop/数据/Single.xlsx'
data = pd.read_excel(file_path,sheet_name='Sheet2')
CME1=data['CME']
flux1 = data['Flux']
channel=[45.5,78,139,245]
x_errors = [7.5,25,36,70]
plt.figure(figsize=(15, 10))
ax1 = plt.subplot(1, 3, 1)
ax2 = plt.subplot(1, 3, 2)
ax3 = plt.subplot(1, 3, 3)
# 查看数据的前几行

alpha_array1=[]
cut_array1=[]

for i in range(0, len(data)):
   row_index = i  # 第一行的索引
   start_column_index = 7  # 从第3列开始

# 获取第一行的数据，从第3列开始
   row_data = data.iloc[row_index, start_column_index:-3]

# 获取对应的列名作为x轴标签
   columns = data.columns[start_column_index:-3]
   valid_data = row_data[row_data.notna()]
   valid_columns = columns[row_data.notna()]
   valid_data = valid_data.astype(float)

   coefficients_alpha = np.polyfit(np.log10(channel[0:len(valid_columns)]),np.log10(valid_data.values), 1)
   polynomial = np.poly1d(coefficients_alpha)

   alpha_array1.append(coefficients_alpha[0])
   cut_array1.append(coefficients_alpha[1])
   x_fit = np.linspace(np.log10(20), np.log10(400), 100)
   y_fit = polynomial(x_fit)
   ax1.plot(10**x_fit, 10 ** y_fit, color=cmap(5), linestyle='dashed', alpha=0.08, linewidth=3)
   ax1.errorbar(channel[0:len(valid_columns)],valid_data.values,xerr=x_errors[0:len(valid_columns)], color=cmap(5), alpha=0.08,fmt='o',capsize=5)
   ax1.grid(alpha=0.2)
ax1.set_xlabel('Electron Energy [Kev]', fontsize=15)
alpha_array1=np.array(alpha_array1)
print(len(alpha_array1))
print(alpha_array1.mean())
cut_array1=np.array(cut_array1)
ax1.plot(10**x_fit,10**(x_fit*alpha_array1.mean()+cut_array1.mean()),color=cmap(5),alpha=1,linewidth=3,label='Single Mean',linestyle='dashed')
ax1.text(0.4,0.9,r'$\alpha$={:.2f}~{:.2f}'.format(alpha_array1.min(),alpha_array1.max()),transform=ax1.transAxes,fontsize=18,color=cmap(5))
ax1.text(0.4,0.8,r'$\alpha_{Mean}$=-1.72',transform=ax1.transAxes,fontsize=18,color=cmap(5))
ax1.set_ylabel(r'Intensity [$KeV^{-1}\ cm^{-2}\ s^{-1}\ sr^{-1}$]', fontsize=15)
ax1.set_ylim(1e2,1e7)
ax1.legend(fontsize=15,loc='lower left')
ax1.set_xscale('log')
ax1.set_yscale('log')

file_path = '/Users/duan/Desktop/数据/Multiple.xlsx'
data = pd.read_excel(file_path,sheet_name='Sheet2')
CME2=data['CME']
flux2=data['Flux']
alpha_array2=[]
cut_array2=[]

for i in range(0, len(data)):
   row_index = i  # 第一行的索引
   start_column_index = 7  # 从第3列开始

# 获取第一行的数据，从第3列开始
   row_data = data.iloc[row_index, start_column_index:-3]

# 获取对应的列名作为x轴标签
   columns = data.columns[start_column_index:-3]
   valid_data = row_data[row_data.notna()]
   valid_columns = columns[row_data.notna()]
   valid_data = valid_data.astype(float)
   coefficients_alpha = np.polyfit(np.log10(channel[0:len(valid_columns)]),np.log10(valid_data.values), 1)
   polynomial = np.poly1d(coefficients_alpha)
   alpha_array2.append(coefficients_alpha[0])
   cut_array2.append(coefficients_alpha[1])
   x_fit = np.linspace(np.log10(20), np.log10(400), 100)
   y_fit = polynomial(x_fit)
   ax2.plot(10**x_fit, 10 ** y_fit, color=cmap(3), linestyle='dashed', alpha=0.08, linewidth=3)
   ax2.errorbar(channel[0:len(valid_columns)],valid_data.values,xerr=x_errors[0:len(valid_columns)], color=cmap(3), alpha=0.08,fmt='o',capsize=5)
   ax2.grid(alpha=0.2)
ax2.set_xlabel('Electron Energy [Kev]', fontsize=15)
alpha_array2=np.array(alpha_array2)
cut_array2=np.array(cut_array2)
ax2.plot(10**x_fit,10**(x_fit*alpha_array2.mean()+cut_array2.mean()),color=cmap(3),alpha=1,linewidth=3,label='Multiple Mean',linestyle='dashed')
ax2.text(0.4,0.9,r'$\alpha$={:.2f}~{:.2f}'.format(alpha_array2.min(),alpha_array2.max()),transform=ax2.transAxes,fontsize=18,color=cmap(3))
print(alpha_array2.mean())
ax2.text(0.4,0.8,r'$\alpha_{Mean}$=-1.79',transform=ax2.transAxes,fontsize=18,color=cmap(3))
#ax2.set_ylabel('Intensity [MeV/cm^2/s/sr]', fontsize=15)
ax2.set_ylim(1e2,1e7)
print(len(alpha_array2))
ax2.legend(fontsize=15,loc='lower left')
ax2.set_xscale('log')
ax2.set_yscale('log')



file_path = '/Users/duan/Desktop/数据/Outside.xlsx'
data = pd.read_excel(file_path,sheet_name='Sheet2')
CME3=data['CME']
flux3 = data['Flux']
alpha_array3=[]
cut_array3=[]

for i in range(0, len(data)):
   row_index = i  # 第一行的索引
   start_column_index = 7  # 从第3列开始

# 获取第一行的数据，从第3列开始
   row_data = data.iloc[row_index, start_column_index:-3]

# 获取对应的列名作为x轴标签
   columns = data.columns[start_column_index:-3]
   valid_data = row_data[row_data.notna()]
   valid_columns = columns[row_data.notna()]
   valid_data = valid_data.astype(float)

   coefficients_alpha = np.polyfit(np.log10(channel[0:len(valid_columns)]),np.log10(valid_data.values), 1)
   polynomial = np.poly1d(coefficients_alpha)
   alpha_array3.append(coefficients_alpha[0])
   cut_array3.append(coefficients_alpha[1])
   x_fit = np.linspace(np.log10(20), np.log10(400), 100)
   y_fit = polynomial(x_fit)
   ax3.plot(10**x_fit, 10 ** y_fit, color=cmap(1), linestyle='dashed', alpha=0.08, linewidth=3)
   ax3.errorbar(channel[0:len(valid_columns)],valid_data.values,xerr=x_errors[0:len(valid_columns)], color=cmap(1), alpha=0.08,fmt='o',capsize=5)
   ax3.grid(alpha=0.2)
ax3.set_xlabel('Electron Energy [Kev]', fontsize=15)
alpha_array3=np.array(alpha_array3)
cut_array3=np.array(cut_array3)
ax3.plot(10**x_fit,10**(x_fit*alpha_array3.mean()+cut_array3.mean()),color=cmap(1),linestyle='dashed',alpha=1,linewidth=3,label='Outside Mean')
ax3.text(0.4,0.9,r'$\alpha$={:.2f}~{:.2f}'.format(alpha_array3.min(),alpha_array3.max()),transform=ax3.transAxes,fontsize=18,color=cmap(1))
print(alpha_array3.mean())
print(len(alpha_array3))
ax3.text(0.4,0.8,r'$\alpha_{Mean}$=-1.94',transform=ax3.transAxes,fontsize=18,color=cmap(1))
#ax3.set_ylabel('Intensity [MeV/cm^2/s/sr]', fontsize=15)
ax3.set_ylim(1e2,1e7)
ax3.legend(fontsize=15,loc='lower left')
ax3.set_xscale('log')
ax3.set_yscale('log')
F_statistic, p_value = stats.f_oneway(alpha_array1,alpha_array2, alpha_array3)

# 打印结果
print(f"F统计量: {F_statistic}")
print(f"p值: {p_value}")

# 判断显著性
alpha = 0.05
if p_value < alpha:
    print("拒绝原假设，至少有一组的均值显著不同。")
else:
    print("不能拒绝原假设，各组均值没有显著差异。")
print(alpha_array1,alpha_array2,alpha_array3)
# 显示图表

fig2= plt.figure(figsize=(15, 10))
axa=fig2.add_subplot(131)
axb=fig2.add_subplot(132)
axc=fig2.add_subplot(133)
axa.scatter(CME1,alpha_array1,color=cmap(5),alpha=1,linewidth=3,label='Single')
axb.scatter(CME2,alpha_array2,color=cmap(3),alpha=1,linewidth=3,label='Multiple')
axc.scatter(CME3,alpha_array3,color=cmap(1),alpha=1,linewidth=3,label='Outside')
axa.set_ylim(-3,-0.5)
axb.set_ylim(-3,-0.5)
axc.set_ylim(-3,-0.5)

axa.set_xscale('log')
axb.set_xscale('log')
axc.set_xscale('log')

axa.set_xlim(400,3000)
axb.set_xlim(400,3000)
axc.set_xlim(400,3000)

corr_coefficient1, p_value1 = pearsonr(np.log10(CME1), alpha_array1)
corr_coefficient2, p_value2 = pearsonr(np.log10(CME2), alpha_array2)
corr_coefficient3, p_value3 = pearsonr(np.log10(CME3), alpha_array3)
coefficients1 = np.polyfit(np.log10(CME1),alpha_array1,1)
polynomial1 = np.poly1d(coefficients1)
xfit=np.linspace(np.log10(10), np.log10(500), 100)
axa.plot(10**xfit, polynomial1(xfit), color=cmap(5), linestyle='solid', alpha=1, linewidth=3,label='{:.2f}'.format(corr_coefficient1))
print(polynomial1)
coefficients2 = np.polyfit(np.log10(CME2), alpha_array2, 1)
polynomial2 = np.poly1d(coefficients2)
axb.plot(10**xfit, polynomial2(xfit), color=cmap(3), linestyle='solid', alpha=1, linewidth=3,label='{:.2f}'.format(corr_coefficient2))
print(polynomial2)
coefficients3 = np.polyfit(np.log10(CME3), alpha_array3, 1)
polynomial3 = np.poly1d(coefficients3)
axc.plot(10**xfit, polynomial3(xfit), color=cmap(1), linestyle='solid', alpha=1, linewidth=3,label='{:.2f}'.format(corr_coefficient3))
print(polynomial3)

axa.legend()
axb.legend()
axc.legend()


fig3= plt.figure(figsize=(15, 10))
axa1=fig3.add_subplot(131)
axb1=fig3.add_subplot(132)
axc1=fig3.add_subplot(133)
axa1.scatter(flux1,alpha_array1,color=cmap(5),alpha=1,linewidth=3,label='Single')
axb1.scatter(flux2,alpha_array2,color=cmap(3),alpha=1,linewidth=3,label='Multiple')
axc1.scatter(flux3,alpha_array3,color=cmap(1),alpha=1,linewidth=3,label='Outside')
axa1.set_ylim(-3,-0.5)
axb1.set_ylim(-3,-0.5)
axc1.set_ylim(-3,-0.5)

axa1.set_xscale('log')
axb1.set_xscale('log')
axc1.set_xscale('log')

axa1.set_xlim(1e-6,1e-3)
axb1.set_xlim(1e-6,1e-3)
axc1.set_xlim(1e-6,1e-3)

corr_coefficient1, p_value1 = pearsonr(np.log10(flux1), alpha_array1)
corr_coefficient2, p_value2 = pearsonr(np.log10(flux2), alpha_array2)
corr_coefficient3, p_value3 = pearsonr(np.log10(flux3), alpha_array3)
coefficients1 = np.polyfit(np.log10(flux1),alpha_array1,1)
polynomial1 = np.poly1d(coefficients1)
xfit=np.linspace(np.log10(1e-6), np.log10(1e-3), 100)
axa1.plot(10**xfit, polynomial1(xfit), color=cmap(5), linestyle='solid', alpha=1, linewidth=3,label='{:.2f}'.format(corr_coefficient1))
print(polynomial1)
coefficients2 = np.polyfit(np.log10(flux2), alpha_array2, 1)
polynomial2 = np.poly1d(coefficients2)
axb1.plot(10**xfit, polynomial2(xfit), color=cmap(3), linestyle='solid', alpha=1, linewidth=3,label='{:.2f}'.format(corr_coefficient2))
print(polynomial2)
coefficients3 = np.polyfit(np.log10(flux3), alpha_array3, 1)
polynomial3 = np.poly1d(coefficients3)
axc1.plot(10**xfit, polynomial3(xfit), color=cmap(1), linestyle='solid', alpha=1, linewidth=3,label='{:.2f}'.format(corr_coefficient3))
print(polynomial3)

axa1.legend()
axb1.legend()
axc1.legend()
plt.show()