def primeOrNot(num):
      n=num
      a="prime"
      for i in range (2,n,1):
            if n%i==0:
                  a="not prime"
      print(a)

primeOrNot(6)