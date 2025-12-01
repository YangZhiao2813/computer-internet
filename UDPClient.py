from socket import *
import os

serverName = '127.0.0.1'  # 服务器地址（本地测试用 127.0.0.1，同一局域网可改服务器IP）
serverPort = 12000
clientSocket = socket(AF_INET, SOCK_DGRAM)

# 待发送的文件（必须和客户端代码在同一文件夹）
file_path = 'send_file.txt'

# 先检查文件是否存在，避免 FileNotFoundError
if not os.path.exists(file_path):
    print(f"错误：找不到文件 {file_path}！")
    clientSocket.close()
    exit()  # 退出程序，避免后续报错

# 读取文件并发送
with open(file_path, 'rb') as f:
    while True:
        data = f.read(1024)  # 每次读取 1024 字节（可根据需求调整）
        if not data:  # 读取完所有数据后停止发送
            break
        clientSocket.sendto(data, (serverName, serverPort))
        print("已发送数据片段...")

clientSocket.close()
print("文件发送完成！")