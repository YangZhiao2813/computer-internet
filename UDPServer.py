from socket import *

serverPort = 12000
serverSocket = socket(AF_INET, SOCK_DGRAM)
serverSocket.bind(('', serverPort))
print("The server is ready to receive（服务器已就绪，等待接收文件...）")

# 写入接收的文件（保存到当前文件夹，命名为 recv_file.txt）
file_path = 'recv_file.txt'
with open(file_path, 'wb') as f:
    while True:
        data, clientAddress = serverSocket.recvfrom(2048)  # 每次接收 2048 字节
        if not data:  # 接收完所有数据后退出循环
            break
        f.write(data)
        print(f"已接收来自 {clientAddress} 的数据片段")

serverSocket.close()
print("文件接收完成！已保存为 recv_file.txt")