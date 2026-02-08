import numpy as np
from scipy import signal
import matplotlib.pyplot as plt
import scipy.io as spio
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import RBF, ConstantKernel as C, WhiteKernel

# 加载数据
wkpath = '/Users/duan/Desktop/数据/Fouier/'
file1 = wkpath + 'ribbion1.sav'
data1 = spio.readsav(file1, python_dict=True, verbose=True)

# 提取信号
lc_1 = data1['slice'][43,:][400:650]
kernel = C(1.0, (1e-3, 1e3)) * RBF(6, (1e-2, 1e2)) + WhiteKernel(noise_level=0.5, noise_level_bounds=(1e-10, 1e+1))

# 创建高斯过程回归模型
gp = GaussianProcessRegressor(kernel=kernel, n_restarts_optimizer=10, alpha=0.0)

# 拟合模型
X=np.arange(len(lc_1))
y=np.array(lc_1)
gp.fit(X.reshape(-1, 1), y)
X_pred = np.linspace(0, 250, 1000).reshape(-1, 1)  # 预测点
y_pred, sigma = gp.predict(X_pred, return_std=True)  # 预测值和标准差

# 预处理
smoothed = signal.savgol_filter(y_pred, 15, 3)
detrended = y_pred- smoothed

# FFT分析
n = len(detrended)
fft_result = np.fft.fft(detrended)
freqs = np.fft.fftfreq(n, d=1)[:n//2]  # 假设采样率为1Hz
magnitude = np.abs(fft_result)[:n//2]
confidence_interval = 1.96 * sigma
# 找到主频
main_freq = freqs[np.argmax(magnitude)]
print(f"Main period: {0.87/main_freq} S")
fig = plt.figure(figsize=(10, 10))
ax1 = fig.add_subplot(211)

#

ax1.plot(X_pred,detrended, label='Detrened Signal', alpha=0.7)
ax1.plot( X_pred,smoothed, label='Smoothed Signal',linestyle='--', alpha=0.6)
#ax1.plot(lc_1, label='Original Signal', alpha=0.4)
ax1.plot(X_pred, y_pred, label='Predicted Signal',alpha=0.5)
ax1.set_xlabel('Time')
ax1.set_ylabel('Amplitude')
ax1.set_title('Original and Smoothed Signals')
ax1.legend()
ax1.grid()

# 绘图
ax2 = fig.add_subplot(212)
ax2.plot(0.87/freqs, magnitude)
ax2.axvline(0.87/main_freq, color='r', linestyle='--', label=f'Main Period: {0.87/main_freq:.3f} s')
ax2.set_xlabel('Period (S)')
ax2.set_ylabel('Magnitude')
ax2.set_title('Frequency Spectrum')
ax2.grid()
ax2.legend()

plt.show()