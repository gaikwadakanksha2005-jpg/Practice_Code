n=int(input("Enter number of elements:"))

arr=[]
for i in range(n):
    num=int(input("Enter Number:"))
    arr.append(num)

for i in range(n):
    for j in range(n-1-i):
        if arr[j]>arr[j+1]:
            arr[j],arr[j+1]=arr[j+1],arr[j]

print("Sorted array:", arr)