# file = open("data.txt") # 打開檔案
# data = file.read() # 讀取檔案內容
# print(data)
# file.close() #關閉檔案

###################################
# # with as 可以自動管理檔案資源
# with open("data.txt") as file2:
#     data2 = file2.read()
#     print(data2)

###################################
try:
    with open("data2.txt") as file3:
        data3 = file3.read()
        print(data3) 
except:
    print("fail to open")