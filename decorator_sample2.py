import time

#用 *args, **kwargs 可以保證：
#不限制參數數量
#不限制參數名稱
#適用於所有函式。
def timer_decorator(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)  # 執行原始函式
        end_time = time.time()
        print(f"{func.__name__} 執行時間: {end_time - start_time:.2f} 秒")
        # return result
    return wrapper

#目的:將原始function增加功能
@timer_decorator
def slow_function1():
    time.sleep(2)  # 模擬耗時操作
    print("test1")
    

@timer_decorator
def slow_function2():
    time.sleep(2)  # 模擬耗時操作
    print("hello world2")
    

# slow_function1()
# slow_function2()
###############################################################
@timer_decorator
def test():
    time.sleep(4)
    print("test decorator.........")

test()


#@timer_decorator 可以輕鬆應用到多個函式，不影響原始邏輯。
#wrapper 負責計算時間，讓 slow_function 保持簡潔。
#這樣的 decorator 讓程式碼更乾淨、可讀性更高，也更容易擴展。