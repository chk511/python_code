class Emp:
    def __init__(self):
        self.salary=0
    def set_salary(self, salary):
        if (salary>40000):
            self.salary = 40000
        else:
            self.salary = salary
    def showSal(self):
        print(f"salary={self.salary}")

class Manager(Emp):
    def __init__(self):
        super().__init__() #呼叫父類別建構方法
        self.bouns = 0
    def set_salary(self, salary): # override
        if (salary>60000):
            self.salary = 60000
        else:
            self.salary = salary
    def showSal(self): # override
        print(f"salary={self.salary+self.bouns}")

Mary = Manager()
Mary.set_salary(70000)
Mary.bouns=2000
Mary.showSal()
