import requests

#定义要访问的网页URL
url = "https://www.tiobe.com/tiobe-index/"

#检查网页是否可以访问
try:
    response = requests.get(url)
    response.raise_for_status()  # 如果请求失败，会抛出异常
except requests.RequestException as e:
    print(f"Error fetching the webpage: {e}")

#检查请求是否成功
if response.status_code == 200:
    #打印网页内容
    print(response.text)