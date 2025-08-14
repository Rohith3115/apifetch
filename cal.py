class Calculator:
    def add(s,a,b):
        return a+b
    def sub(s,a,b):
        return a-b
    def div(s,a,b):
        if b==0:
            print("error")
        else:
            return a/b
    def mul(s,a,b):
        return a*b
calc=Calculator()
print(calc.add(5,6))
print(calc.sub(5,6))
print(calc.div(5,0))