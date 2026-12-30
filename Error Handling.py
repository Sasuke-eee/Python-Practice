try:
    a= int(input("enter a number: "))
    print(f"Multiplication table of {a} is:")

    for i in range(1,11):
        print(f'{a} X {i}= {a*i}')

except ValueError:
    print("Invalid Input Value")


try: 
    name= input("Enter ur name:")
    year_born= int(input("Enter the year u were born: "))
    age= 2026- year_born
    print(f'You are {name} and your age is {age}')
except:
    print("Something went wrong")
