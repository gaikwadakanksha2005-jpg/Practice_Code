n=int(input("Enter Number of Elements:"))
arr=[]
for i in range(n):
    num=int(input("Enter Numbers:"))
    arr.append(num)
for i in range(n-1): 
    min_index=i
    for j in range(i+1,n):
        if arr[j]<arr[min_index]:
            min_index=j
    arr[i], arr[min_index]=arr[min_index],arr[i]
print("Selection sorted Array:",arr)       