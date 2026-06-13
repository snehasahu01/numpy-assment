#question 1
# import numpy as np
# l = [10,20,30,40,50] #1d array
# array = np.array(l)
# print(array)

#question 2
# a = [ [1,2,3],[4,5,6],[7,8,9] ]
# matrix = np.array(a)
# matrix

#question 3 
# np.zeros(6)

#question 4 
# np.zeros for matrix row or cplumns
# np.zeros([4,4]) # row or columns batana pade ga

#question 5 
# np.ones([3,4])

#question 6 
# np.full(5,7)

# question 7 
# np.full([3,3],7)

# question 8 
#np.arange
# arr = np.arange(0,10,3)
# arr

# question 9 
# np.eye() #indentity matrix
# np.eye(4)

#question 10
# np.linspace() #start= 0 ,stop = 1, value = 5
# np.linspace(0,1,5)

# question 11
# np.random.rand() # row , columns
# np.random.rand(3,6)

# question 12
#np.ransom.randint(staet,stop(row,columns)) => randint 1 se 20 ke beach ki random values se matrix create karega
# np.random.randint(1,20,(3,4))

#file 2 
# import numpy as np
# arr = np.arange(12)
# reshaped = arr.reshape(3,4)
# print(reshaped)

# import numpy as np
# arr = np.array [[1,2,3],[4,5,6],[7,8,9]]
# oneD = arr.flatten()
# print(oneD)

# #file 3 
#question 1
# import numpy as np 
# a = np.array([10,20,30,40])
# b = np.array([1,2,3,4])
# # addition of the array
# print(a+b)
# #subtracting the array
# print(a-b)
# # multiplication of array
# print(a*b)

#question 2
# a = np.array([10,20,30,40,50])
# print(a*5)

#question 3
# a = np.array([[10,20,30,40],[50,60,70,80]])
# b = np.array([10,20,30,40])
# print(a+b)

#question 4
# # basic statistical operation perfrom
# arr = np.array([4,78,21,34,100,30])
# #1. sum
# print(f"sum is: {arr.sum()}")
# #2. mean
# print(f"mean is: {arr.mean()}")
# #3. min
# print(f"min is: {arr.min()}")
# #4. max 
# print(f"max is: {arr.max()}")
# #5. standard deviation 
# print(f"standard deviation is: {arr.std()}")
# #6. varaince
# print(f"varaince is: {arr.var()}")

#question 5
# data = np.array([[1,2,3],[4,5,6],[7,8,9]])
# print(f"sum of all: {data.sum()}")
# #axis=0 -> columns
# #axis=1 -> rowa
# print(f"sum of columns: {np.sum(data,axis=0)}")
# print(f"sum of rows: {np.sum(data,axis=1)}")