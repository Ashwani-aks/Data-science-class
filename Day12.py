import numpy as np
arr = np.array([10,40,30,60,90,7,5])
print(arr)

# sort the array
arr_s = np.sort(arr)
print(arr_s)

    #2d 
arr = np.array([[10,40,30],[60,90,7],[5,20,15]])
print(arr)
arr_s = np.sort(arr, axis=0) # sort each column
arr_s = np.sort(arr, axis=1) # sort each row default is row
print(arr_s)

#filter
arr = np.array([10,40,30,60,90,7,5])
arr_f = arr[arr>30]
print(arr_f)
arr_f = arr[(arr>30) & (arr<80)]
print(arr_f)
arr_f = arr[arr%2==0]# even numbers
print(arr_f)

#fancy indexing
arr = np.array([10,40,30,60,90,7,5])
print(arr)
arr_f = arr[[0,2]]# 0 index value and 2 index value
print(arr_f)

#np.where
arr = np.array([10,40,30,60,90,7,5])
arr_f = np.where(arr>30, "true", "false")
print(arr_f)
#if(arr>30):
#    print("true")
#else:
#    print("false")

#concatenate
arr1 = np.array([10,20,30])
arr2 = np.array([1,2,3])
arr3 = np.concatenate([arr1, arr2])
print(arr3)



a = np.array([10,40,30,60,90,7,5])
#      **Statistical Functions**
np.sum(a) #-> Sum of all elements
np.mean(a) #-> Average = Sum of elements / Number of elements
np.median(a) #-> Middle value after sorting
np.min(a) #-> Smallest value in array
np.max(a) #-> Largest value in array
np.var(a) #-> Variance = sum of squared differences from the mean / number of elements
np.std(a) #-> Standard Deviation = √Variance -> Measures spread of data
np.prod(a) #-> Multiplication of all elements
np.cumsum(a) #-> Cumulative (running) sum
np.cumprod(a) #-> Cumulative (running) product
np.argmin(a) #-> Index position of minimum value
np.argmax(a) #-> Index position of maximum value
np.abs(a) #-> Converts negative values to positive -> Absolute value (distance from zero)
np.unique(a) #-> Returns unique values only -> Removes duplicates
np.percentile(a, 50) #-> Finds percentage-based value -> 50th percentile = Median
np.quantile(a, 0.5) #-> Similar to percentile -> 0.5 = 50%
np.ptp(a) #-> Range = Max - Min
np.any(a) #-> True if at least one value is True