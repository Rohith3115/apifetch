arr=[1,2,3,4,5,6]
'''em=[]
b=len(arr)-1
while(b>=0):
    em.append(arr[b])
    b-=1
print(em)'''

step=3
c=arr[step:]
d=arr[:step]
print(c+d)

print([x for x in arr if x%2==0])
new=[x for x in arr if x%2==0]
print(new)
arr=[1,2,3,4,5,6]
print(arr)
new=[]
for i in range(0,len(arr)):
    new.append(arr[len(arr)-i-1])
print(new)
