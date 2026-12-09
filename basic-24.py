def scope():
    var1 =1 #區域變數
    print(f"內部var1= {var1}, var2= {var2}") #在區域變數中找不到var2就會去全域變數中找var2 =20
var1 = 10 #全域變數
var2 = 20 #全域變數
scope()
print(f"外部var1= {var1}, var2 = {var2}")

