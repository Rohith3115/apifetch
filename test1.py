'''a=[100,300,7220,600,250,150,600,700,10]
length=len(a)
c=len(a)
b=length//2
print(b)
arr1=a[:b]
print(arr1)
arr2=a[b:]
print(arr2)
max1=max(arr1)
max2=max(arr2)
min1=min(arr1)
min2=min(arr2)


if c>0:
    if max2>max1:
        print("the greatest value is in max2:")
        if min1 > max2 :
            print("the greatest value is in min1:")
        if min2> max1:
            print("the greatest value is in min2:")
    else:
        print("the greatest value is in max1:")
else:
    print("error")'''

'''
a=input("enter the number")
#b=int(a)
print(a)
'''
prices=[250,300,200,400,500,450,350]
a=int(input("enter a value"))
b=[]
for i in range(0,len(prices)-1):
    if a>=prices[i]:
        b.append(prices[i])
        continue
    else:
        print("no profit")
d=max(b)
c=min(prices)
profit=d-c
print(profit)