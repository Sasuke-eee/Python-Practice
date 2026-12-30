import random as rand
from functools import reduce
def square(x):
    return x**2
def cube(x):
    return x**3
def absolute(x):
    if x>=0:
        return x
    else:
        return -(x)

def Higher_order_function(type):
    if type=='square':
        return square
    elif type=='cube':
        return cube
    elif type=='absolute':
        return absolute
    else:
        print('Invalid Type')

result=Higher_order_function('square')
print(result(3))


def add_ten():
    ten=10
    def add_num(num):
        sum= num+ten
        return sum
    return add_num

result= add_ten()
print(result(5))

#Decorators and Closures

def uppercase_deco(function):
    def wrapper():
        func=function()
        uppercase= func.upper()
        return uppercase
    return wrapper

@uppercase_deco
def greeting():
    return 'Hello'

print(greeting())

#Wrapper accepting para

def deco_with_wrapper(function):
    def wrapper_accepting_para(*args):
        return function(*args), *args
    return wrapper_accepting_para

@deco_with_wrapper
def list_sum(x):
    return x


List=[1,2,3,4,5]
print(list_sum(List))

numbers_str = ['1', '2', '3', '4', '5']  # iterable
numbers_int = map(float, numbers_str) # Map takes a function and iterable as input
# print(list(numbers_int))    # [1, 2, 3, 4, 5]
x=map(list_sum,List)
# print(list(x))


def square(x):
    return x**2

def check_sq(x):
    if x**1/2 in [n for n in range(100)]:
        return True
    else: 
        return False
def sum(x,y):
    return int(x+y)
L1=[1,2,3,4,5,6]
L2=[n for n in range(1,100,3)]
a=map(square,L1)
b=filter(check_sq,L2)
c=reduce(sum,L1)

# print(list(a))
# print(list(b))
# print(c)

