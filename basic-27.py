def sell(**price):
    print(price)

sell(apple=10, ball=15, cat=25)
data = {'arg3':3, 'arg2':'two'}
#sell(data)  error
sell(**data)