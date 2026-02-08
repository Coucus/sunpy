import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import matplotlib as mpl
import scipy.stats as stats
from scipy.stats import pearsonr
#cmap=mpl.cm.get_cmap("tab10", 10)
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
plt.figure(figsize=(12.2,8),dpi=300)
ax1 = plt.subplot(2, 3, 4)
ax2 = plt.subplot(2, 3, 5)
ax3 = plt.subplot(2, 3, 6)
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
ax1.text(0.4,0.9,r'$\alpha$={:.2f}~{:.2f}'.format(-alpha_array1.max(),-alpha_array1.min()),transform=ax1.transAxes,fontsize=18,color=cmap(5))
ax1.text(0.4,0.8,r'$\alpha_{Mean}$=2.01',transform=ax1.transAxes,fontsize=18,color=cmap(5))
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
ax2.text(0.4,0.9,r'$\alpha$={:.2f}~{:.2f}'.format(-alpha_array2.max(),-alpha_array2.min()),transform=ax2.transAxes,fontsize=18,color=cmap(3))
print(alpha_array2.mean())
ax2.text(0.4,0.8,r'$\alpha_{Mean}$=2.16',transform=ax2.transAxes,fontsize=18,color=cmap(3))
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
ax3.text(0.4,0.9,r'$\alpha$={:.2f}~{:.2f}'.format(-alpha_array3.max(),-alpha_array3.min()),transform=ax3.transAxes,fontsize=18,color=cmap(1))
print(alpha_array3.mean())
print(len(alpha_array3))
ax3.text(0.4,0.8,r'$\alpha_{Mean}$=2.22',transform=ax3.transAxes,fontsize=18,color=cmap(1))
#ax3.set_ylabel('Intensity [MeV/cm^2/s/sr]', fontsize=15)
ax3.set_ylim(1e2,1e7)
ax3.legend(fontsize=15,loc='lower left')
ax3.set_xscale('log')
ax3.set_yscale('log')

file_path = '/Users/duan/Desktop/数据/Single.xlsx'
data = pd.read_excel(file_path)
CME1=data['CME']
flux1 = data['Flux']
channel=[14.5,18,22.5,28.5,36,45,57,72,90,115]
x_errors = [1.5,2,2.5,3.5,4,5,7,8,10,15]

ax4 = plt.subplot(2, 3, 1)
ax5 = plt.subplot(2, 3, 2)
ax6 = plt.subplot(2, 3, 3)
# 查看数据的前几行

alpha_array1=[]
cut_array1=[]

for i in range(0, len(data)):
   row_index = i  # 第一行的索引
   start_column_index = 8  # 从第3列开始

# 获取第一行的数据，从第3列开始
   row_data = data.iloc[row_index, start_column_index:-4]

# 获取对应的列名作为x轴标签
   columns = data.columns[start_column_index:-4]
   valid_data = row_data[row_data.notna()]
   valid_columns = columns[row_data.notna()]
   valid_data = valid_data.astype(float)

   coefficients_alpha = np.polyfit(np.log10(channel[0:len(valid_columns)]),np.log10(valid_data.values), 1)
   polynomial = np.poly1d(coefficients_alpha)

   alpha_array1.append(coefficients_alpha[0])
   cut_array1.append(coefficients_alpha[1])
   x_fit = np.linspace(np.log10(10), np.log10(120), 100)
   y_fit = polynomial(x_fit)
   ax4.plot(10**x_fit, 10 ** y_fit, color=cmap(5), linestyle='solid', alpha=0.08, linewidth=3)
   ax4.errorbar(channel[0:len(valid_columns)],valid_data.values,xerr=x_errors[0:len(valid_columns)], color=cmap(5), alpha=0.08,fmt='o',capsize=5)
   ax4.grid(alpha=0.2)
ax4.set_xlabel('Proton Energy [Mev]', fontsize=15)
alpha_array1=np.array(alpha_array1)
print(len(alpha_array1))
print(alpha_array1.mean())
cut_array1=np.array(cut_array1)
ax4.plot(10**x_fit,10**(x_fit*alpha_array1.mean()+cut_array1.mean()),color=cmap(5),alpha=1,linewidth=3,label='Single Mean')
ax4.text(0.4,0.9,r'$\alpha$={:.2f}~{:.2f}'.format(-alpha_array1.max(),-alpha_array1.min()),transform=ax4.transAxes,fontsize=18,color=cmap(5))
ax4.text(0.4,0.8,r'$\alpha_{Mean}$=3.47',transform=ax4.transAxes,fontsize=18,color=cmap(5))
ax4.set_ylabel(r'Intensity [$MeV^{-1}\ cm^{-2}\ s^{-1}\ sr^{-1}$]', fontsize=15)
ax4.set_ylim(10e-5,50)
ax4.legend(fontsize=15,loc='lower left')
ax4.set_xscale('log')
ax4.set_yscale('log')

file_path = '/Users/duan/Desktop/数据/Multiple.xlsx'
data = pd.read_excel(file_path)
CME2=data['CME']
flux2=data['Flux']
alpha_array2=[]
cut_array2=[]

for i in range(0, len(data)):
   row_index = i  # 第一行的索引
   start_column_index = 8  # 从第3列开始

# 获取第一行的数据，从第3列开始
   row_data = data.iloc[row_index, start_column_index:-4]

# 获取对应的列名作为x轴标签
   columns = data.columns[start_column_index:-4]
   valid_data = row_data[row_data.notna()]
   valid_columns = columns[row_data.notna()]
   valid_data = valid_data.astype(float)
   coefficients_alpha = np.polyfit(np.log10(channel[0:len(valid_columns)]),np.log10(valid_data.values), 1)
   polynomial = np.poly1d(coefficients_alpha)
   alpha_array2.append(coefficients_alpha[0])
   cut_array2.append(coefficients_alpha[1])
   x_fit = np.linspace(np.log10(10), np.log10(120), 100)
   y_fit = polynomial(x_fit)
   ax5.plot(10**x_fit, 10 ** y_fit, color=cmap(3), linestyle='solid', alpha=0.08, linewidth=3)
   ax5.errorbar(channel[0:len(valid_columns)],valid_data.values,xerr=x_errors[0:len(valid_columns)], color=cmap(3), alpha=0.08,fmt='o',capsize=5)
   ax5.grid(alpha=0.2)
ax5.set_xlabel('Proton Energy [Mev]', fontsize=15)
alpha_array2=np.array(alpha_array2)
cut_array2=np.array(cut_array2)
ax5.plot(10**x_fit,10**(x_fit*alpha_array2.mean()+cut_array2.mean()),color=cmap(3),alpha=1,linewidth=3,label='Multiple Mean')
ax5.text(0.4,0.9,r'$\alpha$={:.2f}~{:.2f}'.format(-alpha_array2.max(),-alpha_array2.min()),transform=ax5.transAxes,fontsize=18,color=cmap(3))
print(alpha_array2.mean())
ax5.text(0.4,0.8,r'$\alpha_{Mean}$=3.53',transform=ax5.transAxes,fontsize=18,color=cmap(3))
#ax2.set_ylabel('Intensity [MeV/cm^2/s/sr]', fontsize=15)
ax5.set_ylim(10e-5,50)
print(len(alpha_array2))
ax5.legend(fontsize=15,loc='lower left')
ax5.set_xscale('log')
ax5.set_yscale('log')



file_path = '/Users/duan/Desktop/数据/Outside.xlsx'
data = pd.read_excel(file_path)
CME3=data['CME']
flux3 = data['Flux']
alpha_array3=[]
cut_array3=[]

for i in range(0, len(data)):
   row_index = i  # 第一行的索引
   start_column_index = 8  # 从第3列开始

# 获取第一行的数据，从第3列开始
   row_data = data.iloc[row_index, start_column_index:-4]

# 获取对应的列名作为x轴标签
   columns = data.columns[start_column_index:-4]
   valid_data = row_data[row_data.notna()]
   valid_columns = columns[row_data.notna()]
   valid_data = valid_data.astype(float)

   coefficients_alpha = np.polyfit(np.log10(channel[0:len(valid_columns)]),np.log10(valid_data.values), 1)
   polynomial = np.poly1d(coefficients_alpha)
   alpha_array3.append(coefficients_alpha[0])
   cut_array3.append(coefficients_alpha[1])
   x_fit = np.linspace(np.log10(10), np.log10(120), 100)
   y_fit = polynomial(x_fit)
   ax6.plot(10**x_fit, 10 ** y_fit, color=cmap(1), linestyle='solid', alpha=0.08, linewidth=3)
   ax6.errorbar(channel[0:len(valid_columns)],valid_data.values,xerr=x_errors[0:len(valid_columns)], color=cmap(1), alpha=0.08,fmt='o',capsize=5)
   ax6.grid(alpha=0.2)
ax6.set_xlabel('Proton Energy [Mev]', fontsize=15)
alpha_array3=np.array(alpha_array3)
cut_array3=np.array(cut_array3)
ax6.plot(10**x_fit,10**(x_fit*alpha_array3.mean()+cut_array3.mean()),color=cmap(1),alpha=1,linewidth=3,label='Outside Mean')
ax6.text(0.4,0.9,r'$\alpha$={:.2f}~{:.2f}'.format(-alpha_array3.max(),-alpha_array3.min()),transform=ax6.transAxes,fontsize=18,color=cmap(1))
print(alpha_array3.mean())
print(len(alpha_array3))
ax6.text(0.4,0.8,r'$\alpha_{Mean}$=3.75',transform=ax6.transAxes,fontsize=18,color=cmap(1))
#ax3.set_ylabel('Intensity [MeV/cm^2/s/sr]', fontsize=15)
ax6.set_ylim(10e-5,50)
ax6.legend(fontsize=15,loc='lower left')
ax6.set_xscale('log')
ax6.set_yscale('log')
ax4.set_title('Single',fontsize=22,fontweight='bold')
ax5.set_title('Multiple',fontsize=22,fontweight='bold')
ax6.set_title('Outside',fontsize=22,fontweight='bold')

ax1.text(0.01,1.02,'(b1)',transform=ax1.transAxes,
        color='k',fontsize=15,alpha=1)
ax2.text(0.01,1.02,'(b2)',transform=ax2.transAxes,
        color='k',fontsize=15,alpha=1)
ax3.text(0.01,1.02,'(b3)',transform=ax3.transAxes,
     color='k',fontsize=15,alpha=1)
ax4.text(0.01,1.02,'(a1)',transform=ax4.transAxes,
        color='k',fontsize=15,alpha=1)
ax5.text(0.01,1.02,'(a2)',transform=ax5.transAxes,
        color='k',fontsize=15,alpha=1)
ax6.text(0.01,1.02,'(a3)',transform=ax6.transAxes,
        color='k',fontsize=15,alpha=1)
plt.tight_layout()
plt.show()