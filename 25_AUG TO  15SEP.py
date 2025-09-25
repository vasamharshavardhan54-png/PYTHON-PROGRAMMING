#1 Create an array (list) of integers

arr = [10, 20, 30, 40, 50]
# Print the first element (index 0)
print("First element:", arr[0])
# Print the last element (index -1)
print("Last element:", arr[-1])


#2Create an array (list) of integers

arr = [10, 20, 30, 40, 50, 60, 70]
# Print elements from index 2 (inclusive) to index 5 (exclusive)
print("Elements from index 2 to 5:", arr[2:5])


#3Create an array (list) of integers

arr = [10, 20, 30, 40, 50, 60, 70]
# Slice using negative indices: from 3rd-last to 1st-last (exclusive)
# That means: arr[-3:-1] → elements at positions -3 and -2
print("Slice with negative indices:", arr[-3:-1])


#4Create an array (list) of integers

arr = [10, 20, 30, 40, 50, 60, 70]
# Print every second element starting from the beginning
print("Every second element:", arr[::2])


#5Define the array

arr = [5, 10, 15, 20, 25, 30]
# Slice the first 4 elements
# Calculate their sum
total = sum('first_four')


import array
nums = array. array('i',[10,20,30,40,50,60])
print(len(nums))


import array
nums = array.array('i',[10,20,30,40,50,60])
print(sum(nums))



import array
nums = array.array('i',[10,20,30,40,50,60])
print(max(nums))


import array
nums = array.array('i',[10,20,30,40,50,60,])
print(min(nums))

n1= int(input("enter first number"))
n2= int(input("enter second number"))
def mul_number(a,b):
    return a*b
result = mul_number(n1,n2)
print(result)



n= int(input("enter first number"))
def is_even(num):
  if num%2==0:
        print("even")
      else:
        print("odd")
        is_even(n)




n1= int(input("enter number"))
def factorial(n):
    result=1
    for i in range(1,n+1):
        result*= i
        return result
    print(factorial(n1))



n1 =int(input("enter first number"))
n2= int(input("enter second number"))
n3 =int(input("enter third number"))
def largest_of_three(a,b,c):
    if a>=b and a>=c:
        return  a
    elif b>=a and b>=c:
        return b
    else:
        return c
    print(largest_of_three(n1,n2,n3))



    str= input("enter string")
def reverse_string(s):
     return s[::-1]
   print(reverse_string(str))





def count_vowels(word):
    vowels= "aeiouAEIOU"
    count= 0
    for char in word:
     if char in vowels

     def function_nam():
#code black
    print("hello,world!")


def greet():
        print("welcome to python function!")
greet()


def greet_user(name):
  print("Hello", name)
#calling function with argument
greet_user("hero")


def add(a,b):
    print("sumis:",a+b)
add(5,10)


def introduce (name,age):
    print(f"my name is {name} and i am {age} years old.")
introduce(age =29,name = "hero")

def greet (name ="guest"):
    print("hello", name)
greet()
greet("ram")

#adding elements
import array
nums=array.array('i',[1,2,3,4])
nums.append(4)
print(nums)



#insert at specific index
nums.insert(1,10)
print(nums)



#removing elements
nums.remove(10)
print(nums)

for number in range(1,4):
  if number ==2:
    pass # do nothing when number is 2
  prinumber:",number)




  #create integer array import array
  import array
  number = array. array('i',[1,2,3,4,5,])
  print(number)





#create float array
import array
float = array. array ('f',[1.1,2.2,3.3])
print(float)




#accessing elements
import array
nums = array.array('i',[10,20,30,40,50,])
print(nums[0])
print(nums[2])





#slicing arrays
import array
nums = array.array('i',[10,20, 30, 40,50])
print(nums[1:4])



#adding elements
import array
nums=array.array('i',[1,2,3,4])
nums.append(4)
print(nums)



#insert at specific index
nums.insert(1,10)
print(nums)



#removing elements
nums.remove(10)
print(nums)


def square (X):
    return X*X
    numbers = [1,2,3,4,5]
    squared = list (map(square, numbers))
    print(squared)




def is_even(X):
    return X%2==0
numbers =[1,2,3,4,5,6]
even_numbers = list(filter (is_even,numbers))
print(even_numbers)





from functools import reduce
def add (X,Y):
 return X+Y
numbers =[1,2,3,4,5]
sum_number= reduce(add, numbers)
print(sum_number)

import array
numbers = array.array('i',[1,2,3,4,5,])
print(numbers[0])
print(numbers[-1])


import array
nums= array.array('i',[2,3,4,5])
print(nums[2:5])


import array
nums = array.array('i',[1,2,3,4,5,6,7])
slice_array=array[-5:-2]
print("every second elment:", slice_array)

import array
nums = array . array('i',[1,2,3,4,5,6,7])
print(nums)
