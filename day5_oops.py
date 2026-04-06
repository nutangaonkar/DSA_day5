
#----------------------------------------------- Inheritance -----------------------------------------------------------------------
# Extending property from one class to another class is called inheritance
#Reusabity concept
#Base class - parent class
#derived class - child class

#Types - Single, multilevel, multiple

#1.single inheritance

# class College: # parent class  
#   def college_name(self): # member function of college  
#     print("Modern College")  
    
# class Student(College): # child class  
#   def student_info(self): # memeber function  
#     print("Name:   Prashant Jha")  
#     print("Branch: Mechanical")  
     
# obj = Student()# object create child class  
# obj.college_name()  
# obj.student_info()  

#----------------------------------------------------------------------------------------------------------------------------------------

#2.multilevel inheritance

# class College:   #first class  first- level  
#   def college_name(self):  
#     print("Modern College")  


# class Student(College): #second class second - level  
#   def student_info(self):  
#     print("Name:   Prashant Jha")  
#     print("Branch: Mechanical")  


# class Exam(Student): #child class  
#   def subject(self):  
#     print("Subject1: Designe Engineering")  
#     print("Subject2: Math")  
#     print("Subject3: C-Language")  
# obj = Exam()  
# obj.college_name()  
# obj.student_info()  
# obj.subject()  

# O/P-
# Modern College
# Name:   Prashant Jha
# Branch: Mechanical
# Subject1: Designe Engineering
# Subject2: Math
# Subject3: C-Language


#----------------------------------------------------------------------------------------------------------------------------------------
#3.Multiple inheritance

# class SubMarks:                   #class -1
#     math = int(input("Enter paper mark of math: "))
#     DE = int(input("Enter paper mark of DE: "))
#     C = int(input("Enter paper mark of C: "))
#     english = int(input("Enter paper mark of english: "))

# class Practical:              #class -2
#     cprac = int(input("Enter practical mark: "))   

# class Result(SubMarks, Practical):           #child class
#     def total(self):
#         if self.math >= 40 and  self.DE >= 40 and self.C >= 40 and self.english >= 40 and self.cprac >= 40:
#             print("pass")
#         else:
#             print("fail")    

# obj = Result()
# obj.total()


#--------------------Polymorphism------------------------------------------------------------------------------------------------------


# class Principal:  
#     def role(self):  
#         print("principal = I am managing all activity of college")  
  
# class Dean:  
#     def role(self):  
#         print('Dean = I am decision taking person')  
          
# class Hod:  
#     def role(self):  
#         print('Hod = I have responsibility of Teachers and Students')         
# class Faculty:  
#     def role(self):  
#         print('Faculty = I have to complete syllabus successfully')  
  
# def  fun(obj):                                                       # called func obj =1:Dean  
#     obj.role()                                                        # calling func  
# campus=[Principal(),Dean(),Hod(),Faculty()]   
# for obj in campus:                                                    #obj =[0:Principal(),1:Dean(),2:Hod()]  
#     fun(obj)

# principal = I am managing all activity of college
# Dean = I am decision taking person
# Hod = I have responsibility of Teachers and Students
# Faculty = I have to complete syllabus successfully    


#================================================================================================================================================

#### python doesnot support method overloading 

#method overloading

# class Arithmatic:  
#     def add(self,a):  
#         print(a)  
#     def add(self,a,b):  
#         print(a+b)  
#     def add(self,a,b,c):  
#         print(a+b+c)  
# obj = Arithmatic()  
# obj.add(10)  
# obj.add(10,20)
# obj.add(1, 2, 3)

#TypeError: Arithmatic.add() missing 2 required positional arguments: 'b' and 'c'
#Because python is interpretered language so it will check function one by one and execute last function and thats why it calls add(self, a, b,c) for obj.add(10) so that this error is shows

#solution to this method overloading
#To handle overloaded method in python if method with variable number of arguments required then we can handle with default arguments

# class Arithmatic:  
#     def add(self,a=None,b=None,c=None):  
#         if a!=None and b!=None:  
#             print(a+b)  
#         elif a!=None and b!=None and c!=None:  
#             print(a+b+c)  
#         else:  
#             print("enter atleast two argument")     
# obj = Arithmatic()  
# obj.add(10)  
# obj.add(10,20)  
# obj.add(1,2,3)  

#o/p -
# enter atleast two argument
# 30
# 3


#--------------------------------------------------Constructor overloading-----------------------------------------------------------------
# constructor overloading not supported in python. 
# Constructor overloading is not possible in Python If we define multiple constructors then the last constructor will be considered.

# class Arithmatic:  
#     def __init__(self):  
#         print("There is no argument")  
#     def __init__(self,a):  
#         print("passing one argument")  
#     def __init__(self,a,b):  
#         print("passing two arguments")  
  
# obj = Arithmatic()  
# obj = Arithmatic(10)  
# obj = Arithmatic(2,2)  

#o/p - 
# Traceback (most recent call last): 
# File "d:\D-Drive\Python programs\poly.py", 
# line 153, in <module> obj = Arithmatic()
# TypeError: Arithmatic.__init__() missing 2 required positional arguments: 'a' and 'b'


#====================================================================================================================================================
#---------------------------------------------------- method overriding -----------------------------------------------------------------

# class Rbi:
#     def home_loan(self):
#         print("Home loan = 7.5")
#     def car_loan(self):
#         print("car loan = 8%")   

# class Sbi(Rbi):
#     def home_loan(self):
#         print("sbi has provided home loan = 6.5")    


# obj = Sbi()
# obj.home_loan()
# o/p - sbi has provided home loan = 6.5



# class Rbi:
#     def home_loan(self):
#         print("Home loan = 7.5")
#     def car_loan(self):
#         print("car loan = 8%")   

# class Sbi(Rbi):
#     def home_loan(self):
#         print("sbi has provided home loan = 6.5")    
#         super().home_loan()                #using super method you can access parent class method in child class

# obj = Sbi()
# obj.home_loan()

#o/p - sbi has provided home loan = 6.5
# Home loan = 7.5

#=====================================================================================================================================


#constructor overriding

# class Father:
#     def __init__(self):
#         print("father: I am already at breakfast table")

# class Child(Father):
#     def __init__(self):
#         print("Child: I will be late for breakfast")

# obj = Child()
        
#o/p - Child: I will be late for breakfast



#----------------------------------------------------------------------------------------------------------------------------------------------



# class Father:
#     def __init__(self):
#         print("Father: I am already at breakfast table")

# class Child(Father):
#     def __init__(self):
#         print("Child: I will be late for breakfast")
#         super().__init__()   # calling parent constructor

# obj = Child()