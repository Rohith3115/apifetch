prices=[250,300,200,400,500,450,350]
a=[]
for i in range(0,len(prices)-1):
    for j in range(1,len(prices)-1):
        if i>j:
            a.append(prices[i])
            break       
b=max(a)
c=min(prices)
value=b-c
print(value)