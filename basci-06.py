#!/usr/bin/python     
#coding=utf-8

list_data = ('abcd', 786 , 2.23, 'john', 70.2, 786, 786)
tinylist = (123, 'jon')
print(list_data) # 輸出完整列表
print(list_data[0]) # 輸出列表的第一個元素
print(list_data[1:3]) # 輸出第二個至第三個的元素
print(list_data[2:]) # 輸出從第三個開始至列表末尾的所有元素
print(tinylist * 2) # 輸出列表兩次
print(list_data + tinylist) # 打印組合的列表

#走訪
print("..........get elements...........")
print(list_data[2])
for element in list_data:
    print(element)

# list_data[2] = "aaaa"

