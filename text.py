# 检查 SunPy 版本
import sunpy
print(sunpy.__version__)

# 根据版本选择参数
if sunpy.__version__ >= "2.0.0":
    kwargs = {"preserve_datetime": True}
else:
    kwargs = {"preserve_date_obs": True}

