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

#file 4
#question 1
# import numpy as np
# matrix = np.arange(1,13).reshape(4,3)
# # matrix[[row0,col1]],[[row1,col2]]
# matrix [[0,1],[1,2]]

#question 2
# matrix = np.arange(1,13).reshape(4,3)
# # matrix[[row0,col1]],[[row1,col2]]
# # matrix [[0,1],[1,2]]
# print(matrix)
# matrix [[1,2],[0,2]]

#question 3
# arr = np.array([5,7,11,18,30])
# # we will get the indices only which are greate than 10
# np.where(arr > 10)
# #array mai jaha bhi 10 se choti values aa rahi ha waha 0 
# print(np.where(arr > 10 ,arr,0))

# question 4
# arr2 = np.array([23,25,30,50,100,75,80])
# #replace the value with o which are less than 55
# print(np.where(arr2 < 55,0,arr2))

# question 5
#Aam zindagi
# array = np.array([2,10,56,1,54])
# print(np.sort(array))

#question 6
#a = np.array([1,2,3])
# b = np.array([4,5,6])
# np.concatenate([a,b])

#question 7
# matrix sort
# matrix = np.array([[4,3,12],[14,10,15]])
# #1 row wise sort (axis=1)
# np.sort(matrix,axis=1)
# #2 column wise sort (axis=0)
# np.sort(matrix,axis=0)
# #3 sort complete matrix
# np.sort((matrix))

#question 8
# a = np.array([[1,2],[4,5]])
# b = np.array([[7,8],[10,11]])
# #vertical stacking
# np.vstack([a,b])
# #horizontal stacking

#question 9
# a = np.array([[1,2],[4,5]])
# b = np.array([[7,8],[10,11]])
# #vertical stacking
# np.vstack([a,b])
# #horizontal stacking
# np.hstack([a,b])