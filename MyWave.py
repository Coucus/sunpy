import pywt
import numpy as np
from scipy import signal
import matplotlib.pyplot as plt
import scipy.io as spio
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import RBF, ConstantKernel as C, WhiteKernel
from mpl_toolkits.mplot3d import Axes3D
from waveletFunctions import wavelet, wave_signif
# 生成示例数据
wkpath = '/Users/duan/Desktop/数据/Fouier/'
file1 = wkpath + 'ribbion1.sav'
data1 = spio.readsav(file1, python_dict=True, verbose=True)

# 提取信号
lc_1 = data1['slice'][43, :][400:650]
kernel = C(1.0, (1e-3, 1e3)) * RBF(6, (1e-2, 1e2)) + WhiteKernel(noise_level=0.5, noise_level_bounds=(1e-10, 1e+1))

# 创建高斯过程回归模型
gp = GaussianProcessRegressor(kernel=kernel, n_restarts_optimizer=10, alpha=0.0)

# 拟合模型
X = np.arange(len(lc_1)).reshape(-1, 1)
y = np.array(lc_1)
gp.fit(X, y)
X_pred = np.linspace(0, 250, 1000).reshape(-1, 1)  # 预测点
y_pred, sigma = gp.predict(X_pred, return_std=True)  # 预测值和标准差

# 预处理
smoothed = signal.savgol_filter(lc_1, 18, 3)
detrended = lc_1 - smoothed

# 使用 PyWavelets 进行连续小波变换 (CWT)
Period = np.arange(1, 50)  # 尺度范围
coefficients, frequencies = pywt.cwt(detrended, Period, 'cmor1.5-1.0', sampling_period=0.87)

# 绘制小波变换结果
'''plt.figure(figsize=(12, 6))
plt.imshow(np.abs(coefficients), extent=[0, 250, 1, 128], aspect='auto', cmap='viridis', origin='lower')
plt.colorbar(label='Magnitude')
plt.xlabel('Time (s)')
plt.ylabel('Period (s)')
plt.title('Continuous Wavelet Transform (CWT)')
plt.show()'''

# 绘制三维图
time = np.linspace(0, 250, coefficients.shape[1])
period = np.linspace(0, 100, coefficients.shape[0])
power = np.abs(coefficients)**2

time_grid, period_grid = np.meshgrid(time, period)

fig = plt.figure(figsize=(16, 16))
ax = fig.add_subplot(111, projection='3d')
surf = ax.plot_surface(time_grid, period_grid, np.abs(coefficients)**2, cmap='Blues', edgecolor='none')
coi = np.sqrt(2 * Period) * (0.87 / 4)  # COI 公式

ax.set_xlabel('Time (s)')
ax.set_ylabel('Period (s)')
ax.set_zlabel('Magnitude')

ax.set_title('3D Continuous Wavelet Transform (CWT)')
#fig.colorbar(surf, ax=ax, shrink=0.5, aspect=5)

global_ws = (np.sum(power,axis=1))
global_ws_95 = np.percentile(global_ws, 95)
print(period[np.argmax(global_ws)])
plt.show()

