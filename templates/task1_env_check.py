# Lab 1 任务 1：环境验证脚本
# 要求：输出 UV 版本、Python 版本、requests 是否安装、学号姓名、1+2+...+100 的结果

import subprocess
import sys
import os

# 1. 获取 UV 版本
try:
    uv_version = subprocess.check_output(["uv", "--version"], text=True).strip()
    print(f"UV 版本: {uv_version}")
except FileNotFoundError:
    print("UV 未安装，请参考实验手册安装 UV")
    uv_version = None

# 2. 获取 Python 版本
python_version = sys.version
print(f"Python 版本: {python_version}")

# 3. 检查 requests 是否已安装
try:
    import requests
    requests_installed = True
except ImportError:
    requests_installed = False
print(f"requests 库已安装: {requests_installed}")

# 4. 输出学号和姓名（把下面的 XXX 替换成你的信息）
student_id = "2025270057"
student_name = "何启畅"
print(f"学号: {student_id}")
print(f"姓名: {student_name}")

# 5. 计算 1 + 2 + ... + 200
# 提示：可以用 sum(range(1, 201))
total = sum(range(1, 201))  # TODO: 尝试用循环实现，而不是直接调用 sum
print(f"1+2+...+200 = {total}")
#test1