#create student class that takes name & marks 
#of 3 subjects as arguments in contructor.
#then create a method to print the average.
"""class student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
    def average(self):
        sum = 0 
        for value in self.marks :
            sum = sum = value 
        print('hi', self.name,  'your avg score is:', sum/3 )    
       
s1 = student('tony stark',[78,88,54])
s1.average()
s1.name = 'iron man'
s1.average( )"""




"""s2 = student('captain america','85')
print(s1 ,'\n',s2)
print(s1.name,'\n',s1.marks,'\n',s2.name,'\n',s2.marks)"""
#create Account class with 2 attricutes - balance & account no 
#create methdos fr debit cresit and printing the balance
class Account :
   def __init__(self ,bal,acc):
      self.bal = bal
      self.acc = acc
   def debit (self,amount):
      self.bal =- amount
      print(self.get_balance)
   def credit (self,amount):
      self.bal += amount
      print(self.get_balance)
   def get_balance (self):
      return self.bal    


        
acc1 = Account(10000,2121)
print(acc1.bal)
acc1.debit(1000)
"""
   acc1 = Account(1000, 12345)
print(acc1. bal)
print(acc1.acc) """