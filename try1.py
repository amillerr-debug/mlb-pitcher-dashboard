name = 'bob'
print('hello ' + name)
has_money = False
coords = (2.5, 1.5)
#data types: strigs, ints, floats (any decimal), boolean,
# tuple (immutable, list[] (mutable), set {} (cannot cont dups)
#dictionary (key and value)

 #print(10+number) gives error
number = 10
print(10+int(number))

#annotating(makes sure you dont do smn retarded
age: int = 10
first_name: str = 'bob'

#f string
print(f'Name: {name}, Age: {age}')

#functions, makes code reusable, use def
def add(a: float, b: float) -> float:
    return a + b
print(add(1, 2))

#loops, for is for finite, while is infinite
#used with lists nicley
for i in range(3):
    print('Hello')
x = 1
while 3>x:
    print('Goodbye')
    x+=1
#you can print a comparison and it returns boolean
#if elif else
user_input: str = 'abcaivsdpoa'
if user_input == 'hello':
    print('Hello')
elif user_input == 'goodbye':
    print('Goodbye')
else:
    print('Hello')

import math
import math as m

print(math.sqrt(144))