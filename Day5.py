#reverse a list
# list = [1, 2, 3, 4, 5]
# x = list[::-1]
# print(x)


#check a palindrome list
# list = [1, 2, 3, 2, 1]
# if list[::1] == list[::-1]:
#     print("list is palindrome")
# else:
#     print("not palindrome") 


#find common element in two list
# l1 = [1, 2, 3, 4]
# l2 = [3, 4, 5, 6]
# x = []
# for i in l1:
#     if i in l2:
#         x.append(i)         
# print(x)



#------------------------------------------------OOPS-----------------------------------------------------------------------------------------
# class Student:
#     roll_no = 101  #data member
    
#     def studentData(self):      # method/ member function 
#         print("student info")

# obj = Student()

# print(obj.roll_no)   #101
# obj.studentData()   #student info




# class Demo:
#     def __init__(self):
#         print("I am constructor")

#     def msg(self):
#         print("Hello!!")    

# obj1 = Demo()                    #1st object    #O/p - I am constructor

# print(obj1)      #<__main__.Demo object at 0x000001E551F56540>


# obj2 = Demo()          #2nd obj
# obj1.msg()



# class Hod:
#     def __init__(self):          #default constructor
#         self.name = "Nutan"
#         self.age = 21
#         self.empid = 1111

#     def info(self):
#         print("My name is: ", self.name)
#         print("My age is: ", self.age)
#         print("my emp_id is: ", self.empid)

# obj = Hod()        
# obj.info()



# class Hod:
#     def __init__(self, name, age, empid):          # parameterize constructor
#         self.name = name
#         self.age = age
#         self.empid = empid

#     def info(self):
#         print("My name is: ", self.name)
#         print("My age is: ", self.age)
#         print("my emp_id is: ", self.empid)

# obj = Hod("Manwa", 22, 2121)        
# obj.info()




#Instance variable
#Depends on object means each multiple obj points to one variable 


# class New:
#     def __init__(self):
#         self.a = 10

# obj1 = New()            
# obj2 = New()
# obj3 = New()
# print(obj1.a)           #10
# print(obj2.a)           #10
# print(obj3.a)           #10


# obj1.a = 20
# print()
# print(obj1.a)        #20
# print(obj2.a)        #10
# print(obj3.a)        #10



#Declaring instance variable outside a class by using object

# class Student:
#     def __init__(self):          #constructor
#         self.s_name = "prashant"
#         self.s_rollno = 101         #dclaring instance variable inside a constructor

#     def getdata(self):
#         self.s_mb = 2345674567      #dclaring instance variable inside a constructor

# obj = Student()
# obj.getdata()
# del obj.s_mb             #delete instance variable using obj
# obj.s_branch = "CE"       #adding instance variable by using obj
# print(obj.__dict__)




#Static variable --- do not depends on object, 1 static memory = memory
#All objects points to one memory

# class New:
#     a = 10

#     def __init__(self):
#         self.name = "Prashant"

# obj1 = New()     
# obj2 = New() 
# obj3 = New() 
# print(obj1.a)   #10
# print(obj2.a)   #10
# print(obj3.a)    #10


# New.a = 50
# obj1 = New()     
# obj2 = New() 
# obj3 = New() 
# print(obj1.a)     #50
# print(obj2.a)     #50
# print(obj3.a)     #50


# import sys
# class CRUD:
#     def __init__(self):
#         print("Student management system")
#         self.Student_id = []
#         self.student_name = []
#         self.roll_no =[]
#         self.city = []

#     def addStudent(self):
#         self.Student_id.append(input("Enter student id :"))
#         self.student_name.append(input("Enter student name: ")) 
#         self.roll_no.append(input("enter roll number : "))
#         self.city.append(input("enter city name: "))

#     def showStudent(self):

#         for i in range(len(self.Student_id)):
#             print("ID :" + self.Student_id[i] )
#             print("Name: " + self.student_name[i])
#             print("Roll No: " + self.roll_no[i])
#             print("City: " + self.city[i])

#     def removeStudent(self):
#         n = int(input("Enter student id here: "))
#         if n in self.Student_id:
#             index = self.Student_id.index(n)

#             del self.student_name[index]
#             del self.roll_no[index]
#             del self.roll_no[index]
#             del self.city[index]

#             print("Student deleted successfully!\n")
#         else:
#             print("Student not found!\n")
                
#     def updateStudent(self):
#         sid = input("Enter student id to update: ")
#         if sid in self.Student_id:
#             index = self.Student_id.index(sid)

#             self.student_name[index] = input("Enter new name: ")
#             self.roll_no[index] = input("Enter new roll number: ")
#             self.city[index] = input("Enter new city: ")

#             print("Student updated successfully!\n")
#         else:
#             print("Student not found!\n")

# obj = CRUD()


# while True:
#     print("1.Add Student")
#     print("2.Show student")
#     print("3.Update Student")
#     print("4.Delete student")
#     print("5.Exit")


#     choice = int(input("enter your choice"))
#     if choice == 1:
#         obj.addStudent()
#     elif choice == 2:
#         obj.showStudent() 
#     elif choice == 3:
#         obj.updateStudent()
#     elif choice == 4:
#         obj.removeStudent()  
#     elif choice == 5:
#         sys.exit()
#     else:
#         print("wrong choice!")           


#--------------------------------Types of method ------------------------------------------------------------------------------
#Instance method

# class Student:
#     def __init__(self, name, rollno, mob):
#         self.name = name
#         self.rollno = rollno
#         self.mob = mob

#     def display(self):
#         print(self.name, self.rollno, self.mob)

# stud = Student("Nutan", 9, 9874561235) 
# stud.display()   


#static method

# class Student:
#     @staticmethod    #decorator
#     def get_personal_detail(firstname, lastname):
#         print("Your personal details: ", firstname, lastname)


#     @staticmethod    #decorator
#     def contact_detail(mob_no, roll_no):
#         print("Your contact details: ", mob_no, roll_no)

# Student.get_personal_detail("Nutan", "Gaonkar")  
# Student.contact_detail(8788176952, 9)           


#O/P - #Your personal details:  Nutan Gaonkar
       #Your contact details:  8788176952 9


#-------------------------------------------------------------------------------------------------------------------------------------------

