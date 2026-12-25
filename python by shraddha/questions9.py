#define a circle to create with readisu r using the econtructor.
#define an area()metho of the class which calcualtes the are of the circle. Defien aperimeterrr ()methof of the class which allowd yout to calcualte the erimeter circile
"""class circle:
    def __init__(self,radius):
        self.radius = radius
    def area(self): 
        return (22/7)* self.radius **2
    def perimeter(self):
        return 2 * (22/7)*self.radius

c1 = circle(21)          
print(c1.area())
print(c1.perimeter())
###define a employee cass wit attributes role , department salary , this class show edetials () methofs >
#create a n engineer class that inherits properties from employee
class employee :
    def __init__(self,role,dept,salary):
        self.role  = role
        self.dept = dept
        self.salary = salary

    def showdetails (self):
        print("role :",self.role)
        print("dept :",self.dept)
        print("salary:",self.salary)


class Engineer(employee):
    def __init__(self,name,age):
        self.name = name
        self.name = age
        super().__init__("engineer","IT","75.000")
        
eng1 = Engineer("Elon musk",40)
eng1.showdetails()
"""
class order:
    def __init__(self,item,price):
        self.item = item
        self.price = price


    def __gt__(self,ord2):
       return self.price > ord2.price

ord1 = order("chips",20)
ord2 =order("chocolate",100)   
print(ord1>ord2)     