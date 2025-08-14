def Reverse(e):
    b=e 
    rev=0 
    while b>0:
           d=b%10                   
           rev=rev*10+d  
           b=b//10
           print(rev)
Reverse(123)
