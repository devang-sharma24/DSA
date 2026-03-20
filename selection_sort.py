def selection_sort(arr):
    #Check the size of the array
    n = len(arr)

    for i in range(n):
        # Assume the current element is minimum
        min_index = i # assume current index is the minimum initially it will start from 0

        #Find the smallest element's index in the remaining unsorted array
        for j in range(i+1,n):
            if arr[j]<arr[min_index]:
                min_index=j

        # Swap the found minimum element with the first element
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr

arr = [64,25,172,22,101]
sorted_arr = selection_sort(arr)

# First Pass , i = 0 , min_index = 0 Updated Array:- [22,25,172,64,101]
# Second Pass , i = 1 , min_index = 1  Updated Array:- [22,25,172,64,101]
# Third Pass , i = 2, min_index = 2 Updated Array:- [22,25,64,172,101]
# Fourth Pass , i = 3 , min_index = 3 Updated Array:- [22,25,64,101,172]
print("Sorted Array:", sorted_arr)


