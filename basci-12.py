#!/usr/bin/python     
#coding=utf-8

###############################
# print(".......2.........")
# state1 = {0:"Power on",1:"Play",2:"Stop",3:"Power off"}
# print(state1[0])
# print(state1[1])
# print(state1[2])
# print(state1[3])

###############################
# def state(state):
#     if state==0:
#         print("Power on")
#     elif state==1:
#         print("Play")
#     elif state==2:
#         print("Stop")
#     else:
#         print("Power off") 

# print(".......1.........")
# state(0)
# state(1)
# state(2)
# state(3)

# # 可用Python 3.10  match 和 case
def state2(state):
    match state:
        case 0:
            print("Power on")
        case 1:
            print("Play")
        case 2:
            print("Stop")
        case _:
            print("Power off") #case _: 表示「其他情況」，等同於 else。

print(".......1.........")
state2(0)
state2(1)
state2(2)
state2(3)