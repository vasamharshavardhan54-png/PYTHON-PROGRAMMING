#1. write a function mul_numbers(a,b) that
n1 = int(input("enter first number:"))
n2 = int(input("enter second number:"))
def mul_numbers(a, b):
    result = a * b
result= mul_numbers(n1, n2)
print(result)

#2. the function should check if the number r is even or odd and print it
n= int(input("enter a number:"))
def is_even(num):
    if num % 2 == 0:
        print("even")
    else:
        print("odd")
is_even(n)
