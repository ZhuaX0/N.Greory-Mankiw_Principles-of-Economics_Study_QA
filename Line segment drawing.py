import matplotlib.pyplot as plt
import numpy as np

# 设置中文字体（Windows 常用 SimHei，Mac 常用 PingFang SC，Linux 常用 Noto Sans CJK）
plt.rcParams['font.sans-serif'] = ['SimHei']    # 使用黑体显示中文
plt.rcParams['axes.unicode_minus'] = False      # 解决负号 "-" 显示为方块的问题

# 示例曲线
x = np.linspace(0, 10, 100)
y = 2 * x + 1

plt.plot(x, y, label="直线: y = 2x + 1")
plt.xlabel("自变量 X")
plt.ylabel("因变量 Y")
plt.title("经济学示例图")
plt.legend()
plt.grid(True)
plt.show()
