print(".......1.......")
# 建立 
dict1 = {"name":"john",'code':5734, 'dept':'sales'}
print(dict1)
#再新增
dict1['one'] = "this is one"
print(dict1)
print(".......2.......")

dict2 = {}
dict2['one'] = 'one'
dict2[2] = 'two'
print(dict2)

print(".......3.......")
#取值
print(dict1['code'])
print(dict2['one'])
# print(dict1['sample']) # error
print(dict1.get('sample')) #不存在，預設為None
print(dict1.get('sample',"No")) #不存在,指定為No
print(dict1.get('code',"No")) #不存在,指定為No

print(".......4.......")
# 修改
print(dict1)
dict1['name'] = 'Bill'
print(dict1)
print(".......5.......")
print(dict1)
del dict1['name']
print(dict1)

print(".......6.......")
# 取key，藉由key產生value
for key in dict1:
    # print(key)
    # print(dict1[key])
    print(f"{key}->{dict1[key]}")

print(".......7.......")
# 使用items()
for item in dict1.items():
    # print(item)
    print(f"{item[0]}->{item[1]}")

print(".......8.......")
# 使用items()
for key, value in dict1.items():
    print(f"{key}->{value}")