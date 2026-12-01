import math
print("1"+"..."*10)
name = "王太明"  # str
score = 80  # int
print(type(name))
print(type(score))
print(name+"的成績為"+str(score))

#,
print(name, score)  # 間格預設空白，结束换行
print("test1")
print(name, score, sep="&", end=" ")
print("test2")
print(name, score, sep="&", end="\n")
print("test3")

# 參數格式化:%
# %s ==> str
# %d ==> int
# %f float ==> float
# %c ==> char
print("2"+"..."*10)
print("%s的成績為%d" % (name, score))
print("PI= %f" % (math.pi))
print("PI= %10.3f" % (math.pi))#總長度10、小數為3， .也算長度的一個
print("PI= %6.0f" % (math.pi))#總長度6, 小數為0
print("PI= %.3f" % (math.pi)) #小數點3位

# 參數格式化:format
print("3"+".."*10)
print("{}的成績為{}".format(name, score))
print("PI={}".format(math.pi))
print("PI={:10.3f}".format(math.pi))
print("PI={:6.0f}".format(math.pi))
print("PI={:.3f}".format(math.pi))

#f-string python3.6以上
print("4"+".."*10)
print(f"{name}的成績為{score}")
print(f"PI的值={math.pi}")
print(f"PI={math.pi:10.3f}")
print(f"PI={math.pi:6.0f}")
print(f"PI={math.pi:.3f}")



#############################
#############################