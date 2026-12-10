class Animal(): #父類別
    def __init__(self,name):    #建構方法
        self.name = name
    def fly(self):
        print(f"{self.name} fly!")

class Bird(Animal):   #子類別，繼承Animal
    def mymethod(self):
        print("Hello world")

p = Bird("parrot")
p.fly()
p.mymethod()