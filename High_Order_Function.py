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