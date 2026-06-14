import re

text="""
联系电话:13312312312
邮箱:hahaha@qq.com
日期:2026-06-99

备用电话:13000000000
备用邮箱:bushibeiyong@163.com
日期:2025-19-31
"""

phones=re.findall(r"1[3-9]\d{9}",text)

emails=re.findall(r"\w+@\w+\.\w+",text)

dates=re.findall(r"\d{4}-\d{2}-\d{2}",text)

print("手机号：",phones)
print("邮箱：",emails)
print("日期：",dates)