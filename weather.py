CACHE_FILE="weather_cache.json"
import requests
import re
import json
import os
import time
def load_cache():
    if os.path.exists(CACHE_FILE):
        with open(CACHE_FILE,"r",encoding="utf-8") as f:
            return json.load(f)
    return {}

def save_cache(cache):
    with open(CACHE_FILE,"w",encoding="utf-8") as f:
        json.dump(cache,f,ensure_ascii=False,indent=4)

citys=input("天气查询系统开启了,请输入城市(多个城市之间请用逗号隔开):")
cache=load_cache()
city_list=citys.split(",")

print("{:<10}{:<10}{:<20}{:<10}".format("城市","温度","天气","湿度"))
print("-"*50)
for city in city_list:

    city=city.strip()

    if city in cache:
        if time.time()-cache[city]["time"]<3600:

            print("{:<10}{:<10}{:<20}".format(
                city,
                cache[city]["temp"]+"℃",
                cache[city]["weather"]
            ))

            print("湿度:",cache[city]["humidity"],"%")

            if int(cache[city]["temp"])<10:
                print("记得加衣服")

            continue

    if not re.match(r"^[A-Za-z\u4e00-\u9fa5\s'-]+$",city):
        print(city,"格式错误")
        continue

    try:#try except防止程序崩溃
        resp=requests.get(f'https://wttr.in/{city}?format=j1', timeout=5)#requests.get()发送HTTP请求
        if resp.status_code==200:#status_code=200,代表数据返回成功
            data=resp.json()#返回的json数据转为py字典
            temp=data['current_condition'][0]["temp_C"]
            weather=data['current_condition'][0]['weatherDesc'][0]['value']
            humidity=data['current_condition'][0]['humidity']
            cache[city]={
                  "temp":temp,
                  "weather":weather,
                  "humidity":humidity,
                  "time":time.time()
                  }

            save_cache(cache)
            print("{:<10}{:<10}{:<20}{:<10}".format(
                city,
                temp+"℃",
                weather,
                humidity+"%"
                ))
            if int(data['current_condition'][0]["temp_C"])<10:
                print("记得加衣服")
        elif resp.status_code==429:
            print("请求过于频繁，请稍后再试")
        else:
            print("请求失败,",resp.status_code)
    except requests.exceptions.Timeout:
        print("请求超时")
    except requests.exceptions.ConnectionError:
        print("网络链接失败")
    except KeyError:
        print(city,"不存在")
