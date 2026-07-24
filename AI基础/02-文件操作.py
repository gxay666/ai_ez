#打开文件
f = open("AI基础\\resource\\Claude-code-API.txt", "r", encoding="utf-8")

#读取文件内容
content = f.read()

#打印文件内容
print(content)

#关闭文件
f.close()

#写文件
f = open("AI基础\\resource\\Claude-code-API.txt", "w", encoding="utf-8")

#==========================释放资源==========================
# try:
#     #写入内容
#     f.write("Hello, World!")
# except Exception as e:
#     print(f"写入文件时出错: {e}")
# finally:
#     f.close()

#=========================释放资源2(优先)==========================

with open("AI基础\\resource\\Claude-code-API.txt", "w", encoding="utf-8") as f:
    f.write("Hello, World!")