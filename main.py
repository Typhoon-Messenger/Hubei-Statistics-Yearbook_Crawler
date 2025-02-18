from module import *
from pathlib import Path
import time
print('### 欢迎使用IMCRY首个爬虫 ###')
print('Version:1.0.0')
input("请按回车键继续！")
allcity_msg = Get_All_City_Link()
city_name_list = []
if allcity_msg == None:
    input('数据获取失败，请按任意键退出')
    exit
print('已抓取省内各城市名称及链接：')
print('0.全部城市')
def Print_city_msg():
    num = 0
    for cityname in allcity_msg:
        num += 1
        city_name_list.append(cityname)
        print(f"[{num}] {cityname}:{allcity_msg[cityname]}")

def choose_city():
    try:
        user_choose_city_num = 0
        user_input_str = input('请输入要查询城市的序号(退出请输入exit)：')
        if user_input_str == 'exit':
            exit()
        user_choose_city_num = int(user_input_str)
    except Exception:
        print("输入错误，已自动选择[全部]")
    if user_choose_city_num == 0:
        for x in city_name_list:
            link = Get_City_File_Link(allcity_msg[x])
            print(x,link)
            time.sleep(0.5)
        print('暂不支持一键全部下载！！！')    
        Print_city_msg()
        choose_city()
    elif user_choose_city_num <= len(city_name_list):
        global user_choose_city_name
        global user_choose_city_link
        user_choose_city_name = city_name_list[user_choose_city_num-1]      # 用户选择的城市名
        user_choose_city_link = allcity_msg[user_choose_city_name]          # 用户选择的城市页面链接
        print(f"用户选择：{user_choose_city_name} {user_choose_city_link}")
        go_city()
    else:
        print('输入错误！！！')
        choose_city()

city_downloads_dict = {}
def go_city():
    print('========================================================')
    print(f"### 已获取到 [{user_choose_city_name}] 年鉴下载链接 ###")
    #print(city_file_msg)
    input_str = input('请输入 Y 确认下载：')
    if input_str.lower() == 'y':
        Start_Download_file()
    Print_city_msg()
    choose_city()

def Start_Download_file():
    city_file_msg = Get_City_File_Link(user_choose_city_link)
    i = 0
    for x in city_file_msg:
        i += 1
        city_file_name = x
        city_file_link:str = city_file_msg[x]
        city_file_link = city_file_link.replace('http','https')
        print(f"[{i}] {city_file_name}: {city_file_link}")
        city_downloads_dict[city_file_name] = city_file_link
    for x in city_downloads_dict:
        print('========================================================')
        print(f"开始下载：{x}")
        Path(user_choose_city_name).mkdir(parents=True,exist_ok=True)
        file_path = str(Path.cwd()) + '\\' + user_choose_city_name + '\\' + x
        download_file_with_progress(city_downloads_dict[x],file_path)
        time.sleep(2)
    print('========================================================')
    print(f"[{user_choose_city_name}] 年鉴下载完毕！")
    print('========================================================')
    Print_city_msg()
    choose_city()

Print_city_msg()
choose_city()