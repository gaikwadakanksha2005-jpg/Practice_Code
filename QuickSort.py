
n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    num = int(input("Enter Number: "))
    arr.append(num)

def quick_sort(arr):

    if len(arr) <= 1:
        return arr

    pivot = arr[-1]

    left = []
    right = []

    for i in range(len(arr)-1):  #exclude last element boz last element is pivot
        if arr[i] < pivot:
            left.append(arr[i])
        else:
            right.append(arr[i])

    return quick_sort(left) + [pivot] + quick_sort(right)  #add kleft,pivot,right element

arr = quick_sort(arr)

print("Sorted array:", arr)
