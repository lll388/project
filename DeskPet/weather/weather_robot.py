import requests
import re
from lxml import html 
import json
import pandas as pd
oneday_URL='https://www.weather.com.cn/weather1d/101180801.shtml'
sevsenday_URL="https://www.weather.com.cn/weather/101180801.shtml"
fiftheenday_URL="https://www.weather.com.cn/weather15d/101180801.shtml"
SAVE_PATH = "C:/Users/lenovo/Desktop/网络机器人/kaifeng_weather.xlsx"
def dayweather(url):
    response=requests.get(url,timeout=60)
    response.encoding="utf-8"
    document=html.fromstring(response.text)
    day_show=document.xpath('//ul[@class="clearfix"]/li[contains(.,"白天")]/h1/text()')
    day_wea=document.xpath('//ul[@class="clearfix"]/li[contains(.,"白天")]/p[@class="wea"]/@title')
    day_sky=document.xpath('//ul[@class="clearfix"]/li[contains(.,"白天")]/div[@class="sky"]/span/text()')
    day_tem=document.xpath('//ul[@class="clearfix"]/li[contains(.,"白天")]/p[@class="tem"]/span/text()')
    day_win=document.xpath('//ul[@class="clearfix"]/li[contains(.,"白天")]/p[@class="win"]/span/@title')
    day_sun=document.xpath('//ul[@class="clearfix"]/li[contains(.,"白天")]/p[@class="sun sunUp"]/span/text()')

    day_weather={
        "日期":day_show[0].strip() if day_show else "",
        "天气情况":day_wea[0].strip() if day_wea else "",
        "天空状态":day_sky[0].strip() if day_sky else "",
        "温度":day_tem[0].strip() if day_tem else "",
        "风向":day_win[0].strip() if day_win else "",
        "日出时间":day_sun[0].strip() if day_sun else ""
        
    }
    return day_weather
def nightweather(url):
        response=requests.get(url,timeout=60)
        response.encoding="utf-8"
        document=html.fromstring(response.text)
        day_show=document.xpath('//ul[@class="clearfix"]/li[contains(.,"夜间")]/h1/text()')
        day_wea=document.xpath('//ul[@class="clearfix"]/li[contains(.,"夜间")]/p[@class="wea"]/@title')
        day_sky=document.xpath('//ul[@class="clearfix"]/li[contains(.,"夜间")]/div[@class="sky"]/span/text()')
        day_tem=document.xpath('//ul[@class="clearfix"]/li[contains(.,"夜间")]/p[@class="tem"]/span/text()')
        day_win=document.xpath('//ul[@class="clearfix"]/li[contains(.,"夜间")]/p[@class="win"]/span/@title')
        day_sun=document.xpath('//ul[@class="clearfix"]/li[contains(.,"夜间")]/p[@class="sun sunDown"]/span/text()')
        night_weather={
            "日期":day_show[0].strip() if day_show else "",
            "天气情况":day_wea[0].strip() if day_wea else "",
            "天空状态":day_sky[0].strip() if day_sky else "",
            "温度":day_tem[0].strip() if day_tem else "",
            "风向":day_win[0].strip() if day_win else "",
            "日落时间":day_sun[0].strip() if day_sun else ""

        }
        return night_weather
def timeweather(url):
        response=requests.get(url,timeout=60)
        response.encoding="utf-8"
        document=html.fromstring(response.text)
        scripts=document.xpath("//script[contains(.,'var observe24h_data')]/text()")
        if scripts:
            weajson = re.search(r"var observe24h_data\s*=\s*(\{.*?\}\s*\})\s*;", scripts[0], re.S)
            if weajson:
                data = json.loads(weajson.group(1))
                timedata=data["od"]["od2"][0]
                time_time=timedata["od21"]+"点"
                time_tem=timedata["od22"]+"°C"
                time_win=timedata["od24"]
                time_weather={
                  "当日时间":time_time,
                  "温度":time_tem,
                  "风向":time_win
                }
                return time_weather
        return {}
def makefile(weather1,weather2,weather3):
     with pd.ExcelWriter(SAVE_PATH) as writer:
        pd.DataFrame([weather1]).to_excel(writer, sheet_name="白天", index=False)
        pd.DataFrame([weather2]).to_excel(writer, sheet_name="夜间", index=False)
        pd.DataFrame([weather3]).to_excel(writer, sheet_name="实况", index=False)
def main():
     makefile(dayweather(oneday_URL),nightweather(oneday_URL),timeweather(oneday_URL))
if __name__=="__main__":
     main()

      
            