import json

with open("weather.json","r",encoding="utf-8") as f:
    data=json.load(f)

print(f"{'日期':<15}{'温度':<10}{'趋势'}")
print("-"*35)

for i,item in enumerate(data):

    if i==0:
        trend="-"
    else:
        if item["temp"]>data[i-1]["temp"]:
            trend="↑"
        elif item["temp"]<data[i-1]["temp"]:
            trend="↓"
        else:
            trend="→"

    print(f"{item['date']:<15}{item['temp']:<10}{trend}")