try:
    num1 = int(input("請輸入第一個整數"))
    num2 = int(input("請輸入第二個整數"))
    r = num1 % num2
except KeyboardInterrupt:
    print("使用者中斷程式")
except ValueError:
    print("輸入發生非數值的錯誤!")
except Exception as e: #分母為0
    print(f"發生{e}的錯誤!")
else:
    print(f"ans={r}")
finally:
    print("一定會執行的錯誤!")

# 3 4
# 3.2
# abc
# 3 0
# ctrl + c