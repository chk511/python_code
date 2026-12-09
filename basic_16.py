# 10 到 20 之間的數字是否為質數
# for num in range(10,21):
#     print(f"num={num}")
#     for i in range(2,num):
#         print(f"i={i}")
#     print("......")
#####################################
for num in range(10,21):
    print(f"num={num}")
    for i in range(2,int(num/2)+1):# 根據因數反覆運算，計算到一半即可
        if num%i==0: #確定第一個因數
            j=num/i # 計算第二個因數
            print(f"{num}等於{i}*{j:.0f}")
            break
    else:
        print(f"{num}是一個質數")
print("................")

#################################
for num in range(10,21):
    print(f"num={num}")
    for i in range(2,int(num**0.5)+1):# 根據因數反覆運算，計算到開根號
        if num%i==0: #確定第一個因數
            j=num/i # 計算第二個因數
            print(f"{num}等於{i}*{j:.0f}")
            break
    else:
        print(f"{num}是一個質數")
print("................")

