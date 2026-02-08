import numpy as np
from scipy.optimize import minimize
import matplotlib.pyplot as plt


# 定义分段函数
def piecewise(x, alpha1, alpha2, Eb, C):
    condition1 = x <= Eb * (alpha2 - alpha1)
    condition2 = x > Eb * (alpha2 - alpha1)

    part1 = C * x ** (-alpha1) * np.exp(-x / Eb)
    part2 = C * x ** (-alpha2) * np.exp(alpha1 - alpha2) * ((alpha2 - alpha1) * Eb) ** (alpha2 - alpha1)

    return np.where(condition1, part1, part2)


# 数据
data_channel = np.array([14.5, 18, 22.5, 28.5, 36, 45, 57, 72, 90])  # x值
data_example = np.array([184.5000153, 102.0799942, 37.55999756, 17.4090004,
                         6.802000046, 2.171399832, 0.522930026, 0.066514999, 0.0116734])  # y值


# 正态分布负对数似然函数
def neg_log_likelihood_normal(params):
    # 解包参数：α1, α2, Eb, C, 对数标准差
    alpha1, alpha2, Eb, C, log_sigma = params
    sigma = np.exp(log_sigma)  # 确保标准差为正

    # 计算模型预测值
    model = piecewise(data_channel, alpha1, alpha2, Eb, C)

    # 正态分布负对数似然函数
    n = len(data_example)
    residuals = data_example - model
    return 0.5 * n * np.log(2 * np.pi) + n * log_sigma + np.sum(residuals ** 2) / (2 * sigma ** 2)


# 参数初始猜测
initial_guess = [
    1.2,  # alpha1: 低能段幂律指数
    3.2,  # alpha2: 高能段幂律指数
    40.0,  # Eb: 指数衰减特征能量
    1e2,  # C: 归一化常数
    np.log(10.0)  # log_sigma: 对数标准差（确保正性）
]

# 参数约束
bounds = [
    (1.1, 10.0),  # alpha1
    (1.1, 100.0),  # alpha2 (必须大于alpha1)
    (10.0, 100.0),  # Eb
    (1e1, 1e4),  # C
    (np.log(0.1), np.log(100000.0))  # log_sigma范围
]

# 使用L-BFGS-B算法优化
result = minimize(
    neg_log_likelihood_normal,
    initial_guess,
    bounds=bounds,
    method='L-BFGS-B',
    options={'maxiter': 1000, 'ftol': 1e-8}
)

# 输出拟合结果
if result.success:
    fitted_params = result.x
    # 提取参数并转换标准差
    alpha1, alpha2, Eb, C, log_sigma = fitted_params
    sigma = np.exp(log_sigma)

    print("拟合成功!")
    print(f"alpha1 = {alpha1:.4f}")
    print(f"alpha2 = {alpha2:.4f}")
    print(f"Eb = {Eb:.4f}")
    print(f"C = {C:.4f}")
    print(f"标准差 σ = {sigma:.4f}")
    print(f"负对数似然值 = {result.fun:.4f}")
else:
    raise RuntimeError("拟合失败: " + result.message)

# 计算拟合曲线和预测区间
fitted_curve = piecewise(data_channel, alpha1, alpha2, Eb, C)
E0 = Eb * (alpha2 - alpha1)  # 转折点

# 95% 预测区间
z = 1.96  # 95% 置信区间对应的z值
lower_bound = fitted_curve - z * sigma
upper_bound = fitted_curve + z * sigma

# 绘制结果
plt.figure(figsize=(10, 8))

# 原始数据和拟合曲线
plt.scatter(data_channel, data_example, color='red', label='观测数据', s=70, zorder=5)
plt.plot(data_channel, fitted_curve, 'b-', lw=2, label='拟合曲线', zorder=4)

# 预测区间
#plt.fill_between(data_channel, lower_bound, upper_bound, color='blue', alpha=0.2, label='95% 预测区间')

# 转折点
plt.axvline(x=E0, color='gray', linestyle='--', label='转折点')

plt.xscale('log')
plt.yscale('log')
plt.xlabel('能量通道', fontsize=12)
plt.ylabel('流量', fontsize=12)
plt.title('分段幂律谱拟合结果 (正态分布假设)', fontsize=14)
plt.legend()
plt.grid(True, which="both", ls="--", alpha=0.7)
plt.show()

