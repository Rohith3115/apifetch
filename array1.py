arr = [1,7,3,4,5,8,3,6,3,5]
b=len(arr)
print(b)
a = []
for i in range(len(arr)):
    if arr[i] not in arr[i+1:]: 
        a.append(arr[i])         
print(a)