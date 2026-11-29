#oops 
"""class student:
    name = 'karan kumar'
s1 = student()
print(s1.name)
class car:
    name  = 'bmw'
    colour = 'black'
    engine = 'v6'
    
c1 = car()
print(c1.name , c1.colour , c1.engine)     

class student:
    name = 'karan kumar'
    def __init__(self,fullname):#you can use any thing inplace of self like abcd
        print(self)
        self.name = fullname
        print("adding student record in database")
s1 = student('izan')
print(s1.name)

class student:
    college_name = "ABAC College"

    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    def welcome(self):
        print("welcome student,",self.name)

    def get_marks(self):
      return self.marks
    
s1 = student('karan',97)
s1.welcome 
print(s1.get_marks())
s2 = student('shraddha',95)    
print(s1.name,s1.marks)
print(s2.name,s2.marks)

#static methods
class student:
    @staticmethod
    def hello():
        print('helllo')

s1 = student()
s1.hello()        """
#abstraction and encapsulation
class car :
    def __init__(self):
        self.acc = False
        self.brk = False 
        self.clutch = False
    def start (self):
        self.clutch = True
        self.acc = True 
        print('car starts...')
car1 = car ()
car1.start( )            