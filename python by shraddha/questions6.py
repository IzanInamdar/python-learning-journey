#lets practice 
"""def printlist(a):
    print(len(a))
    return len(a)

print)
def printlist(a):
    for i in range(0 , len(a),1):
        print(a[i],end = '\t' )
b = [2,3,56,74,32]
printlist(b)
n = int(input('enter the number'))
def factorial(n):
    fact = 1
    for i in range(1 , n+1,1):
        fact = fact * i 
    print(fact)    
factorial(n)

def oddeven():
    n =int(input('enter the number'))
    if(n%2==0):
        print('its even')
    else:
        print('its odd')

oddeven()  

def sumofn(n):
    if(n == 0):
        return 0 
    return sumofn(n-1) + n 
   
print(sumofn(10))"""
def printlist(a,i):
    if(i==len(a)):
        return  
    print(a[i])
    printlist(a,i +1 )
b = [2,4,6,7,3,45,6,7,4]
printlist(b,0)