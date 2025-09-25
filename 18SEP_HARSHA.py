 #adding 2 arrays
import array
a= array.array('i',[1,2,3,])
b= array.array('i',[4,5,6])
result= array.array('i',(a[i]+b[i] for i in range (len(a))))
print(result)




#using numpy array (vectorized)
import numpy as np
a= np. array([1,2,3,])
b= np. array ([4,5,6])
result= a+b
print (result)
 #creating a numpy array 
#1D array 
arr1= np. array([1,2,3,4,5])
print(arr1)


#2D array(matrix)
arr2= np. array ([[1,2,3],[4,5,6]])
print(arr2)
import "numpy"  as  np
arr = np.array([1,2,3,4,5])
print(arr.ndim)      #Return the number of dimensions (axes) of the array

print(arr.shape) #Return a tuple shouing the size of the array in  each dimension(row,column, etc.).

print(arr.size) #Return the total number of elements in the array

print(arr.dtype) #Return the data type of the elements in the array
 #Creating Arrays with Numpy
import "numpy" as np
print(np.zeros(5))    #Creating an array of 5
print
