# top_data = input("請輸入上底長度: ")
# bottom_data = input("請輸入下底長度: ")
# height_data = input("請輸入高度: ")
# area= (int (top_data) + int (bottom_data))* int (height_data)*0.5
# print(f"梯形面積為:{area:.2f}")

# height= input("請輸入身高(cm): ")
# weight= input("請輸入體重(kg): ")
# BMI = int (weight)  / (int (height)*0.01)*(int (height)*0.01)
# if (BMI<18.5):
#     print("體重過輕")
# elif (BMI<24):
#     print("體重過輕")
# elif(BMI<27):
#     print("正常範圍")
# elif(BMI<30):
#     print("輕度肥胖")
# elif(BMI<35):
#     print("中度肥胖")
# else:
#     print("重度肥胖")

mode = input("要轉換(1)公尺->英尺 (2)公斤->英磅: ")

def state(mode):
    match mode:
        case '1':
            num = input("請輸入欲轉換的數字: ")
            print(f"{float(num):.6f}公尺 = {float(num) * 3.28:.6f}英尺")
        case '2':
            num = input("請輸入欲轉換的數字: ")
            print(f"{float(num):.6f}公斤 = {float(num) * 2.2:.6f}英磅")
        case _:
            print("無此選項")

state(mode)
