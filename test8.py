'''
nums=[2,7,11,15,11,15]
unique_list=[]
[unique_list.append(i) for i in nums if i not in unique_list]
print(unique_list)
'''
#a=[if n% i!=0 for n in range(2,50)]

#print(a)

'''
for i in range(2, 51):
    is_prime = True
    for j in range(2, i):
        if i % j == 0:
            is_prime = False
            break
    if is_prime:
        print(i)
'''
nums=[11,2,7,15,3,6,9,0,14,24,23]
for i in nums:
    for j in nums:
        if i+j==9:
            a=nums.index(i)
            b=nums.index(j)
            print(a,b)
        else:
            j=j+1
