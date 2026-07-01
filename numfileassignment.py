#assignment no 1
# question 1 
# import numpy as np 
# l = [10,20,30,40,50]
# array = np.array (l)
# print(array)

#question 2 
# import numpy as np
# l = [[1,2,3],[4,5,6],[7,8,9]]
# array = np.array(l)
# print(array)

#question 3
# import numpy as np 
# l = ([5])
# array = np.zeros(l)
# print(array)

#question 4 
# import numpy as np
# l = ([2,4])
# array = np.zeros(l)
# print(array)

#queation 5 
# import numpy as np 
# l = ([6])
# array = np.ones(l)
# print(array)

#question 6 
# import numpy as np 
# array = np.full([3,3],9)
# print(array)

# question 7 
# import numpy as np 
# array = np.arange(0,21,2)
# print(array)

#question 8 
# import numpy as np 
# array = np.linspace(0,1,6)
# print(array)

#question 9
# import numpy as np
# array = np.identity(5)
# print(array)

#question 10
# import numpy as np 
# array = np.random.randint(1,21,(3,3))
# print(array)

#assignment 2 
# question 1 
# import numpy as np 
# array = np.array([10,20,30,40,50])
# print("shape:",array.shape)
# print("dimensions:",array.ndim)
# print("size:",array.size)
# print("dtipe:",array.dtype)

#question 2
# import numpy as np 
# array = np.array([[1,2,3],[4,5,6]])
# print(array.shape)

#question 3 
# import numpy as np
# array = np.array([5,10,15,20,25])
# print(array[0])
# print(array[-1])

#question 4
# import numpy as np 
# array = np.array([[10,20,30],[40,50,60],[70,80,90]])
# print(array[1,1])

#question 5 
# import numpy as np
# array = np.array([[1,2,3],[4,5,6],[7,8,9]])
# print(array[2,2])

#question 6 
# import numpy as np 
# array = np.array([10,20,30,40,50,60])
# print(array[1:5])

#question 7
# import numpy as np 
# array = np.array([1,2,3,4,5,6,7,8,9])
# print(array[:5])

#question 8 
# import numpy as np
# array = np.array([[1,2,3],[4,5,6],[7,8,9]])
# print(array[0:2])

#question 9 
# import numpy as np 
# array = np.array([[10,20,30],[40,50,60],[70,80,90]])
# print(array[0:,:2])

#question 10
# import numpy as np 
# array = np.array([5, 12, 18, 25, 30, 7])
# print(array[array > 15])

#assignment 3
#question 1
# import numpy as np
# array1 = np.array([1,2,3,4])
# array2 = np.array([10,20,30,40])
# print(array1+array2)

#question 2
# import numpy as np
# array1 = np.array([2,4,6])
# array2 = np.array([3,5,7])
# print(array1*array2)

#question 3
# import numpy as np
# array = np.array([10,20,30,40])
# print(array+5)

#question 4
# import numpy as np
# array = np.array([1,2,3,4])
# print(array*3)

#question 5
# import numpy as np
# array = np.array([[1,2,3],[4,5,6]])
# print(array+10)

#question 6
# import numpy as np
# array = np.array([5,10,15,20])
# print(np.sum(array))

#question 7
# import numpy as np
# array = np.array([10,20,30,40,50])
# print(np.mean(array))

#question 8
# import numpy as np
# array = np.array([12,45,7,89,23])
# print("maximum value:",np.max(array))
# print("minimum value:",np.min(array))

#question 9
# import numpy as np
# array = np.array([[1,2,3],[4,5,6]])
# print(f"{np.sum(array,axis=1)}")

#question 10
# import numpy as np
# array = np.array([[1,2,3],[4,5,6]])
# print(f"{np.sum(array,axis=0)}")

#assignment 4
#question 1
# import numpy as np
# array = np.array([10,20,30,40,50,60])
# print(array[[0,2,5]])

#question 2
# import numpy as np
# array = np.array([5,15,25,35,45])
# print(array[[1,4]])

#question 3
# import numpy as np
# array = np.array([[10,20,30],[40,50,60],[70,80,90]])
# print(array[[0,1,2],[0,1,2]])

#question 4
# import numpy as np
# array = np.array([5,12,18,25,30,7])
# print(array[array > 15])

#question 5
# import numpy as np
# array = np.array([2,4,7,10,13,16])
# print(array[array % 2 == 0])

#question 6
# import numpy as np
# array = np.array(np.sort([25,10,40,5,30]))
# print(array)

#question 7
# import numpy as np
# array = np.array(np.argsort([50,20,70,10]))
# print(array)

#question 8
# import numpy as np
# array1 = [1,2,3]
# array2 = [4,5,6]
# concatenated = np.concatenate((array1,array2))
# print(concatenated)

#question 9
# import numpy as np
# array1 = [1,2,3]
# array2 = [4,5,6]
# vartical = np.vstack((array1,array2))
# print(vartical)

#question 10
# import numpy as np
# array1 = [10,20,30]
# array2 = [40,50,60]
# horizontal = np.hstack((array1,array2))
# print(horizontal)

#assignment 5
#question 1
# import numpy as np
# array = np.array([10,20,30,40,50])
# print(array.shape)
# print(array.ndim)
# print(array.size)
# print(array.dtype)

#question 2
# import numpy as np
# array = np.array([[1,2,3],[4,5,6],[7,8,9]])
# print(array.shape)

#question 3
# import numpy as np
# array = np.array([10,20,30,40,50])
# print(array[[0,2,4]])

#question 4
# import numpy as np
# array = np.array([10,20,30,40,50,60])
# print(array[2:6])

#question 5
# import numpy as np
# array = np.array([[10,20,30],[40,50,60],[70,80,90]])
# print(array[[0,1,2],[0,1,2]])

#question 6
# import numpy as np
# array = np.array([12,56,14,2,67,87,74])
# print(array[array > 15])

#question 7
# import numpy as np
# array = np.array([10,20,30,40,50])
# print(array + 10)

#question 8
# import numpy as np
# a = np.array([[1,2,3],[4,5,6],[7,8,9]])
# b = np.array([[12,34,21],[45,67,89],[23,56,78]])
# print(f'sum : {a+b}')
# print(f'mean : {np.mean(a+b)}')
# print(f'max : {np.max(a+b)}')
# print(f'min :{np.min(a+b)}')

# question 9
# import numpy as np 
# a = np.array([[34,75,86],[34,83,95],[42,10,20]])
# print(np.sort(a,axis=0))
# print(np.sort(a,axis=1))

#question 10
# import numpy as np
# a = np.array([10,20,30,40,50])
# b = np.array([1,2,3,4,5])
# print(np.concatenate([a,b]))
# print(np.vstack([a,b]))

