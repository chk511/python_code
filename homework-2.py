
# def cal(start, end):
#     total_sum = 0
#     total_prod = 1
#     for i in range(start, end + 1):
#         total_sum += i
#         total_prod *= i
#     return total_sum, total_prod

# start_val = int(input("起始值:"))
# end_val = int(input("終止值:"))

# s, p = cal(start_val, end_val)
# print(f"累加和為:{s}，乘積值為:{p}")

def c_to_f(DC):
    DF = DC * 1.8 + 32
    return DF

c = float(input("請輸入攝氏溫度:"))
f = c_to_f(c)
print(f"華氏溫度為: {f:.1f}度")