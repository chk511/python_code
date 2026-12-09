#string
print(".........1.........")

for letter in 'python':
    print(f"current letter:{letter}")

#list
print(".........2.........")

fruits = ['banana', 'apple', 'mango']
for f in fruits:
    print(f"current fruit: {f}")

print(".........3.........")
#dict
dict_data = {'banana':20, 'apple':50, 'mango':30}
for name, key in dict_data.items():
    print(f"{name}數量為{dict_data[name]}")

#################################################
# dict to list
print(".......4.......")
list_data = []
for name, num in dict_data.items():
    list_data.append(name)
    list_data.append(num)
    print(list_data)
    print("#####")
print(list_data)

# list內有多個dict
print(".......5.......")
items = [
    {'name':'bill', 'score':60},
    {'name':'mary', 'score':90},
    {'name':'jimmy', 'score':60},
    {'name':'jerry', 'score':50},
    {'name':'milton', 'score':60},
    {'name':'north', 'score':90},
    {'name':'Larry', 'score':60},
]
# print(items[0])
for i in items:
    if i['score']==60:
        print (i['name']) 

print("###############################")
for item in items:
    print (f"name= {item['name']} score= {item['score']}")


#使用for in，當list內為dict，item為call by reference不是call by value
print(".........7.........")
#call by value
list_data1 = [1,2,3,4]
for e in list_data1:
    e=e+10
print(list_data1)

#call by reference
#item為字典的引用，指向記憶體位置
for item in items:
    item["score"]=item["score"]+10 #item 是 items 列表中的每個字典的引用（reference），而不是複製（copy）
print(items)
