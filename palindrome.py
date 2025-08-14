def palindrome(num):
        n=num
        p=0
        print(num)
        while(n>0):
               d=n%10                    
               p=p*10+d    
               n=n//10  
        if p==num:
             print("palindrome")
        else:
             print('not palindrome')
palindrome(123321)
