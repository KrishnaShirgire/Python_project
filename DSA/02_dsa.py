# *********************SORTING******************

# 1. selection sort

# for ascending order -->> time complexity -> o(n^2)
l1 = [2,5,6,3,8,4,7,9,1,15,10,0]
def selec_ascen(l1):
    for i in range(0,len(l1)):
        for j in range(i+1,len(l1)):
            if l1[i] > l1[j]:
                l1[i] , l1[j] = l1[j] , l1[i]
    return l1
# print(selec_ascen(l1))

# desecending order -->> time complexity -> o(n^2)
def selec_decen(l):
    for i in range(0,len(l)):
        for j in range(i+1,len(l)):
            if l[i] < l[j]:
                l[i],l[j] = l[j],l[i]
    return l
# print(selec_decen(l1))

# 2. Bubble sort

# for ascending order -->> time complexity -> o(n^2) -> for average and worst case

def bubble_ascen(l):
    n=len(l)
    for i in range(n-2,-1,-1):
        for j in range(0,i+1):
            if (l[j] > l[j+1]):
                l[j],l[j+1] = l[j+1],l[j]
    return l
# print(bubble_ascen(l1))

# best case --> when list is already sorted -> time complexity -> o(n)
def bubble_ascen1(l):
    n=len(l)
    for i in range(n-2,-1,-1):
        is_swap = False
        for j in range(0,i+1):
            if (l[j] > l[j+1]):
                l[j],l[j+1] = l[j+1],l[j]
                is_swap = True
        if is_swap == False:
            return l
    return l
# print(bubble_ascen(l1))

# descending order using bubble sort
def bubble_descen1(l):
    n=len(l)
    for i in range(n-2,-1,-1):
        is_swap = False
        for j in range(0,i+1):
            if (l[j] < l[j+1]):
                l[j],l[j+1] = l[j+1],l[j]
                is_swap = True
        if is_swap == False:
            return l
    return l
# print(bubble_descen1(l1))

# 3. Insertion sort  -->> putting an element in an sorted way

# ascending order using insertion sort
def insertion_ascen(l):
    for i in range(1,len(l)):
        if l[i] < l[i-1]:
            key=l[i]
            for j in range(i-1,-2,-1):
                if l[j] > key and j>=0:
                    l[j+1] = l[j]
                else:
                    break
            l[j+1] = key
    return l
# print(insertion_ascen(l1))

# descending order using insertion sort
def insertion_decen(l):
    for i in range(1,len(l)):
        if l[i] > l[i-1]:
            key=l[i]
            for j in range(i-1,-2,-1):
                if l[j] < key and j>=0:
                    l[j+1] = l[j]
                else:
                    break
            l[j+1] = key
    return l
# print(insertion_decen(l1))


# 4. Merg sort

# merging two sorted array left,right (two array must be sorted)
def merge_sorted_arr(left,right):
    n,m=len(left),len(right)
    i,j=0,0
    result = []
    while i<n and j<m:
        if left[i] < right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    if i < n:
        while i<n:
            result.append(left[i])
            i+=1
    else:
        while j <m:
            result.append(right[j])
            j+=1
    return result

left = [1,2,3,4]
right = [1,1,3,4,5,6,7]
# print(merge_sorted_arr(left,right))

# time complexity -->> o(nlog2(n)) -> log2(n) for merge_sort_ascen due to recurrsion -> n for merge_sorted_arr called two merge two array
def  merge_sort_ascen(arr):
    if len(arr) <= 1:  # abse condition
        return arr
    mid = len(arr)//2
    left_half = arr[:mid] # create a array of half elements of array of left side
    right_half = arr[mid:] # create a array of half elements of array of right side
    left_arr = merge_sort_ascen(left_half) # # take left half and call merge_sort_ascen
    right_arr = merge_sort_ascen(right_half)  # take right half and call merge_sort_ascen
    return merge_sorted_arr(left_arr,right_arr)  # merge to sorted array and return

# print(merge_sort_ascen([10,9,8,7,6,5,4,3,2,1]))

# 5. Quick sort

# putting pivot at correct index
def pivot_postion(arr,low,high):
    i,j=low,high
    while i<j:
        pi = arr[low]
        while arr[i] <= pi and i<high:
            i+=1
        while arr[j] > pi and j > low:j
            j-=1
        if i<j:
            arr[i],arr[j] = arr[j],arr[i]
    arr[low],arr[i-1] = arr[i-1],arr[low]
    return i-1
# print(pivot_postion([4,1,7,6,3,2,8],0,6))


# time complexity -->> o(nlog2(n))  for best and average case  and  for worst case it is o(n^2)
def quick_sort_ascen(arr,low,high):
    if low < high:
        pi_index = pivot_postion(arr,low,high)
        quick_sort_ascen(arr,low,pi_index-1)
        quick_sort_ascen(arr,pi_index+1,high)
    return arr
# print(quick_sort_ascen([2,3,1,7,6,4,8],0,6))