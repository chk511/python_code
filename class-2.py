class Student:
    def __init__(self):#建構方法
        self.sno="" #屬性
        self.sname="" #屬性
    def iam(self): #方法
        print(f"I am {self.sno}:{self.sname} 3Q")

s1 = Student()
s1.sno = '1001'
s1.sname = 'John'
s1.iam()

s2 = Student()
s2.sno = '1002'
s2.sname = 'Mary'
s2.iam()

