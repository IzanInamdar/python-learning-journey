"""          class Account :
    def __init__(self,acc_no,acc_pass):
        self.acc_no = acc_no
        self.acc_pass = acc_pass
acc1 = Account("124354","ABCDE")
print(acc1.acc_no)
print(acc1.acc_pass)
del acc1.acc_no
print(acc1.acc_no)


class car:
    @staticmethod
    def start():
        print("car started..")
    @staticmethod
    def stop():
        print("car stopped.")

class A :
    vara = "welcome a " 
class B :
    varb = "welcome b " 
class C(A,B):
    varc = "welcome c "
c1 = C()
print(c1.varc,c1.vara,c1.varb)    
class  Student :
    def __init__(self,phy,chem,math):
        self.phy = phy
        self.chem = chem
        self.math = math
        self.percentage = str((self.phy + self.chem + self.math)/3) + '%'
stu1 = Student(98,97,99)
print(stu1.percentage) 
#polymorphism
print(1+3)
print('izan' + 'bhai ')
print([1,2,3] + [3,2,4])
class complex():
    def __int__(self,real,img):
        self.real = real
        self.img = img

    def shownum(self):
        print(self.real,'i + ',self.img,'j')    

num1 = complex(43,54) """
class student :
    def __init__(self,phy,chem,math):
               self.phy = phy
               self.chem = chem 
               self.math = math
               self.percentage = str((self.phy + self.chem + self.math)/3)+ '%'
stu1 = student(98,65,76)               
print(stu1.percentage)     

                                


        