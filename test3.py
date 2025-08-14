prices=[250,300,200,400,500,450,350]
a=int(input("enter the day"))
c=prices[a-1:]
b=[]
g=prices[a-1]
for i in range(0,len(c)):
    if g<=c[i]:
        b.append(c[i])
        d=max(b)
        f=min(prices)
        profit=d-f
        print(profit)
    else:
        print("no profit")
