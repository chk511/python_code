for num in range(1,11):
    if (num==3):
        break  #結束這層迴圈
    print(num)
print("########################")

for num in range(1, 11):
    if (num==3):
        continue  #跳過這一次迴圈繼續下一次
    print(num)

print("########################")
for num in range(1, 11):
    if (num%2 !=0):
        continue #跳過奇數繼續下一次迴圈
    print(num)  

print("########################")
for num in range(1, 11):
    if (num%2 ==0):
        continue #跳過奇數繼續下一次迴圈
    print(num)  