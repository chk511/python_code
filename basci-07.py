print("............1...........")
#建立
dict1 = {"name":"John", 'code':5734, 'dept':'sales'}
print(dict1)
#再新增
dict1['one'] = "this is one"
print(dict1)
print("............2...........")

dict2 = {}
dict2['one'] = "one"
dict2['2'] = "two"
print(dict2)

print("............3...........")
#取值
print(dict1['code'])
print(dict2['one'])
# print(dirct1['sample']) #KeyError: 'sample'
print(dict1.get('sample')) #None
print(dict1.get('sample', "not found")) #not found
print("............4...........")