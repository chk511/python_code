#宣告list
print("..........1............")
list_data = ['abcd',786, 2.23, 'john',70.2,786,786]
print(list_data)
tinylist = [123, 'joe']
print(tinylist)
print(list_data[0])
print(list_data[1:3])
print(list_data[2:])
print(list_data*2)
print(list_data+tinylist)
print("..........2............")
#update
print(list_data)
list_data[2] = "aaaa"
print(list_data)
#delete
print("..........3............")
print(list_data)
del list_data[1]
print(list_data)
#append
print("..........4............")
print(list_data)
list_data.append('dddd')
print(list_data)
#insert
print("..........4............")
print(list_data)
list_data.insert(2,"eeee")
print(list_data)

#走訪
print("..........5............")
print(list_data[2])
for e in list_data:
    print(e)

print("..........6............")
print(len(list_data))

print("..........7............")
print(f"count of 786: {list_data.count(786)}")