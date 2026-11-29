#recursion
"""def show(n):
    if(n ==0 ):
        return 
    print(n)
    show(n-1)
    print('end')
show(5)    
def fact(n):
    if(n==0 or n ==1):
        return 1
    else :
        return n * fact(n-1)
print(fact(5))
def printlist(a,i):
    if(i==len(a)):
        return  
    print(a[i])
    printlist(a,i +1 )
b = [2,4,6,7,3,45,6,7,4]
printlist(b,0)
def greet(name="Izan"):
    print("Hello", name)

greet()
greet("Rahul")
def average(a, b, c):
    total = a + b + c
    print(total / 3)

result = average(10, 20, 30)
print(result)"""
def discount(price , percent = 10):
       return price - ( price * (percent/100))
print(discount(100))
print(discount(100,20))