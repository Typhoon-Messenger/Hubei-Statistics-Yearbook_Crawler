import requests
import sys
from pathlib import Path
from bs4 import BeautifulSoup
headers = {'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0.0.0 Safari/537.36'}
def Get_All_City_Link()->list[dict]:
    """获取省内所有城市的名称及年鉴页面链接"""
    url = 'https://tjj.hubei.gov.cn/tjsj/sjkscx/tjnj/gsztj/whs/'
    html_res = requests.get(url,headers=headers)
    html_res.encoding = 'utf-8'
    soup = BeautifulSoup(html_res.text,'html.parser')
    try:
        html_li = soup.find_all('li',id!=0)
        if html_li == False:
            return None
        html_a_dict = {}
        for li in html_li:
            a_tag = li.find('a')
            a_title = a_tag.get('title')
            a_href = a_tag.get('href').replace('../','https://tjj.hubei.gov.cn/tjsj/sjkscx/tjnj/gsztj/')
            a_href = a_href.replace('./','https://tjj.hubei.gov.cn/tjsj/sjkscx/tjnj/gsztj/whs/')
            html_a_dict[a_title] = a_href
        return html_a_dict
    except Exception as e:
        print(f"发生错误:{e}")
        return None

def Get_City_File_Link(url:str):
    #url = 'https://tjj.hubei.gov.cn/tjsj/sjkscx/tjnj/gsztj/whs/'
    """获取指定城市的年鉴文件的链接
    Args:
        url (str): 指定城市的年鉴摘要页
    Returns:
        dict: {'文件名':'URL'}
    """
    html_res = requests.get(url,headers=headers)
    html_res.encoding = 'utf-8'
    soup = BeautifulSoup(html_res.text,'html.parser')
    #html_ul = soup.find_all('ul',attrs={'class':'list-b hover-style1'})
    try:
        html_ul = soup.find('ul',attrs={'class':'list-b hover-style1'})
        if html_ul == False:
            return None
        html_a = html_ul.find_all('a')
        a_dict = {}
        for a in html_a:
            a_title = a.get('title')
            a_link = a.get('href')
            try:
                type_index = a_link.rindex('.')
                len_link = len(a_link)
                file_type = ''
                for x in range(type_index,len_link):
                    file_type = file_type + a_link[x]
                file_name = str(a_title) + file_type
            except Exception as e:
                print(f"发生错误:{e}")
                return None
            a_dict[file_name] = a_link
        return a_dict
    except Exception as e:
        print(f"发生错误:{e}")
        return None

def Create_Dir(path:str):
    Path(path).mkdir(parents=True,exist_ok=True)
    
def bytes_to_mb(size_in_bytes):
    return size_in_bytes / (1024 * 1024)

def download_file_with_progress(url, save_path):
    try:
        # 发送 GET 请求
        response = requests.get(url, stream=True)
        response.raise_for_status()

        # 获取文件总大小
        total_size = int(response.headers.get('content-length', 0))
        downloaded_size = 0

        # 打开一个本地文件用于保存下载的内容
        with open(save_path, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):  # 按块下载
                file.write(chunk)
                downloaded_size += len(chunk)

                # 转换为 MB
                downloaded_size_mb = bytes_to_mb(downloaded_size)
                total_size_mb = bytes_to_mb(total_size)

                # 打印进度
                progress = downloaded_size / total_size * 100
                sys.stdout.write(f"\r下载进度: {progress:.2f}% | 已下载: {downloaded_size_mb:.2f} MB / 总大小: {total_size_mb:.2f} MB")
                sys.stdout.flush()

        print("\n文件已成功下载到",save_path)
    except requests.exceptions.RequestException as e:
        print(f"下载失败: {e}")
def bytes_to_mb(size_in_bytes):
    return size_in_bytes / (1024 * 1024)

def download_file_with_progress(url, save_path):
    try:
        # 发送 GET 请求
        response = requests.get(url, stream=True,headers=headers)
        response.raise_for_status()

        # 获取文件总大小
        total_size = int(response.headers.get('content-length', 0))
        downloaded_size = 0

        # 打开一个本地文件用于保存下载的内容
        with open(save_path, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):  # 按块下载
                file.write(chunk)
                downloaded_size += len(chunk)

                # 转换为 MB
                downloaded_size_mb = bytes_to_mb(downloaded_size)
                total_size_mb = bytes_to_mb(total_size)

                # 打印进度
                progress = downloaded_size / total_size * 100
                sys.stdout.write(f"\r下载进度: {progress:.2f}% | 已下载: {downloaded_size_mb:.2f} MB / 总大小: {total_size_mb:.2f} MB")
                sys.stdout.flush()

        print("\n文件已成功下载到", save_path)
    except requests.exceptions.RequestException as e:
        print(f"下载失败: {e}")

if __name__ == '__main__':
    #print(Get_City_File_Link())
    print(Get_All_City_Link())