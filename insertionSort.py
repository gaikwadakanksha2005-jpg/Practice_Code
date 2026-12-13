n=int(input("Enter number of element:"))
arr=[]
for i in range(n):
    num=int(input("Enter Number:"))
    arr.append(num)
for i in range(1,n):   #start from second element
    key=arr[i]          #store current element
    j=i-1              #previous index

    while j >=0 and arr[j]>key:   #check condition
        arr[j+1]=arr[j]         #swap 
        j=j-1
    arr[j+1]=key               #insert in correct position
print("Sorted Array:",arr)         