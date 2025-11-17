# class Cars:
#     def __init__(self,name,color,type):    #initialisation
#         self.name=name
#         self.color=color
#         self.type=type
#     def start(self):
#         print(self.name)
# obj=Cars("Benz","red","Manual")
# obj.start()            


# class Animal:
#     def  __init__(self,name,legs,food,color):
#         self.name=name
#         self.legs=legs
#         self.food=food
#         self.color=color
#     def walk(self):
#         print("Animal",self.name,"walk on",self.legs,"legs and eats",self.food)

# A=Animal("Lion",4,"meat","brown")
# A.walk()
# B=Animal("Tiger",4,"meat","yellow")
# B.walk()



# class school:
#     def __init__(self,block,standard,division,teacher):
#         self.block=block
#         self.standard=standard
#         self.division=division
#         self.teacher=teacher
#     def about(self):
#         print(self.standard,"standard located in the",self.block,"block")
        
# A=school("U","7th","C","nihana")        
# A.about()


# class calculator:
#     def __init__(self,x,y):
#         self.x=x
#         self.y=y
#     def add(self):
#         print(self.x + self.y)    
#     def sub(self):
#         print(self.x - self.y)
#     def mul(self):
#         print(self.x * self.y)    
#     def div(self):
#         print(self.x / self.y)   
# a=int(input("Enter num1 : "))
# b=int(input("Enter num2 : "))
 
# A=calculator(a,b)                
# A.add()
# A.sub()
# A.mul()
# A.div()        
        


# employee name ,salary, departmnt add a method bonus 10% to the salary

# class Employee:
#     def __init__(self,name,salary,dep):
#         self.name=name
#         self.salary=salary
#         self.dep=dep
#     def bonus(self):
#         print(self.salary + (self.salary*10/100))
# A=Employee("nihana",50000,"manager")
# A.bonus()            



     # -----TYPES OF INHERITANCE----- 
      
      
#  process of inheriting or deriving the properties and behaviuor of existing  class by child class 

# single: single parent,single child
# multiple
# multi-level
# heirarchical
# hybride

# process of inheriting the properties and  behaviuor of existing class by a child class.
        

        #----single inheritance----

# class teacher:
#     def __init__(self,name,department,phone):
#         self.name=name
#         self.department=department
#         self.phone=phone
#     def teach(self):
#         print("Teacher",self.name,self.department,self.phone)
# class student(teacher):
#     def __init__(self,name,department,phone,games):
#         teacher.__init__(self,name,department,phone)
#         self.games=games
#     def study(self):
#         print("Student",self.name,self.games)
# obj=student("Anu","IT",8113097532,"Football")
# obj.study()
# obj.teach()            
                
        
# class employee1:
#     def __init__(self,name,id,email,phone,salary):
#         self.name=name
#         self.id=id
#         self.email=email
#         self.phone=phone
#         self.salary=salary
#     def emp1(self):
#         print("Arun",8987,7372543634,self.salary)
# class employee2(employee1):
#     def __init__(self, name, id, email, phone,age, salary,experience):
#         super().__init__(name, id, email, phone, salary)        #super()
#         self.age=age
#         self.experience=experience
#     def emp2(self):
#         print(self.name,self.id,self.phone,self.salary,self.age,self.experience)
# ob=employee2("Adhi",6789,"adhi@gmail.com",1234567781,27,45000,"5 years")
# ob.emp1()
# ob.emp2()        


            #---multiple-------

#(parent,parent,child)

# class Animals:
#     def __init__(self,name,leg):
#         self.name=name
#         self.leg=leg
# class Birds:
#     def __init__(self,wings):
#         self.wings=wings
# class Duck(Animals,Birds):
#     def __init__(self, name, leg,food,wings):
#         Animals.__init__(self,name, leg)
#         Birds.__init__(self,wings)
#         self.food=food
# ob=Duck("kakhicampbell",2,"little fish",2)
# print(ob.name,ob.food,ob.leg,ob.wings)        


                
# class Course:
#     def __init__(self,name,fee):
#         self.name=name
#         self.fee=fee
# class Addon: 
#     def __init__(self,course):
#         self.course=course
# class DA(Course,Addon):
#     def __init__(self, name,course, fee,payment):
#         Course.__init__(self,name, fee)  
#         Addon.__init__(self,course)
#         self.payment=payment
# obj=DA("Data Analytics","Add on Bussiness analytics",50000,"5000/month")        
# print(obj.name,obj.course,obj.fee,obj.payment)
               
        
            #----Multi-level------

#(grand parent,parent,child)

# class India:
#     def people(self):
#         print("speaks different language")
# class kerala(India):
#     def language(self):
#         print("speaks malayalam")
# class Idukki(kerala):
#     def food(self):
#         print("kappa")
# obj=Idukki()
# obj.food()
# obj.language()        
                     

# class Firstclass:
#     def Agrade(self):
#         print("excellent")
# class Secondclass(Firstclass):
#     def Bgrade(self):
#         print("very good")
# class Thirdclass(Secondclass):
#     def Cgrade(self):
#         print("good")
# obj=Thirdclass()
# obj.Cgrade()
# obj.Bgrade()     
# obj.Agrade()   


            #---hierarchical-----

#single parent ,multiple child
#must be created an obj for each child class

# class Language():
#     def __init__(self,name,family):
#         self.name=name
#         self.family=family
#     def display(self):
#         print("Language  ",self.name)    
#         print("Family  ",self.family)
# class Python(Language):
#     def  __init__(self,version,paradigm ,name, family):
#         super().__init__(name, family)  
#         self.version=version
#         self.paradigm=paradigm
#     def python(self):
#         print("name ",self.name,"version ",self.version)
#         print("programming paradigm:",self.paradigm)
# class Javascipt(Language):
#     def __init__(self,interpreter, name, family):
#         super().__init__(name, family)  
#         self.interpreter=interpreter
#     def js(self):
#         print("name ",self.name)
#         print("interpreter:",self.interpreter)
# class C(Language):
#     def __init__(self, name, family,compiler):
#         super().__init__(name, family) 
#         self.compiler=compiler
#     def c(self):
#         print("Name ",self.name)
#         print("Compiler",self.compiler)

# obj=Python("3.12","object-oriented","Python","Indo-European")
# obj.python()
# obj.display()

# obj1=Javascipt("SpiderMonkey","Javascipt","Indo-European")
# obj1.js()
# obj1.display()                        

# obj1=C("C","Indo-European","GCC")
# obj1.c()
# obj1.display()                        


        #---hybrid-----

#combination of multiple inheritance and heirarchical inheritance

# class food:
#     def __init__(self,name,type):
#         self.name=name
#         self.type=type
#     def fd(self):
#         print("Name :",self.name)
#         print("Type :",self.type)
# class drinks:
#     def __init__(self,price):
#         self.price=price
#     def drk(self):
#         print("Price :",self.price)
# class drinkstype(food,drinks):
#     def __init__(self, name, type,price):
#         food.__init__(self,name, type) 
#         drinks.__init__(self,price)        
# class  hot(drinkstype):
#     def __init__(self, name, type, price):
#         super().__init__(name, type, price)
#     def fire(self):
#         print() 
# class cool(drinkstype):
#     def __init__(self, name, type, price):
#         super().__init__(name, type, price)
#     def ice(self):
#         print()

# obj=hot("coffee","golden coffee",2000)
# obj.fire()
# obj.fd()
# obj.drk()


# obj=cool("orange","fresh juice",90)
# obj.ice()
# obj.fd()
# obj.drk()

        
                
        #---ABSTACTION-----

# hiding the unnecessary details of a system and exposing
                    #    only the essential functionalities to the user
#ABC method   ,@abstractmethod(decorator of a function)  
# pass- used for representing a function is not null  
# abc(abstract base class)         

from abc import ABC ,abstractmethod

# class Transport(ABC):
#     @abstractmethod
#     def travel(self):
#         pass
# class Bus(Transport):
#     def travel(self):
#         print("Travelling on the road")   
# class Train(Transport):
#     def travel(self):
#         print("Travelling on the tracks")
# class Plane(Transport):
#     def travel(self):
#         print("travelling in the Air")
# ob=Bus()
# ob.travel()
# ob=Train()
# ob.travel()
# ob=Plane()
# ob.travel()          


# class Polygon(ABC):
#     def __init__(self,l,b,h,a,c):
#         self.l=l
#         self.b=b
#         self.h=h
#         self.a=a
#         self.c=c
        
#     @abstractmethod
#     def perimeter(self):
#         pass
#     @abstractmethod
#     def area(self):
#         pass
    
# class Rectangle(Polygon):
#     def __init__(self, l, b, h, a,c):
#         super().__init__(l, b, h, a,c)
#     def area(self):
#         print(self.l*self.b)   
#     def perimeter(self):
#         print(2*(self.l+self.b))
# class Square(Polygon):
#     def __init__(self, l, b, h, a,c):
#         super().__init__(l, b, h, a,c)
#     def area(self):
#         print(self.a**2)      
#     def perimeter(self):
#         print(4*(self.a)) 
# class Triangle(Polygon):
#     def __init__(self, l, b, h, a,c):
#         super().__init__(l, b, h, a,c)
#     def area(self):
#         print(0.5*self.b*self.h)    
#     def perimeter(self):
#         print(self.a+self.b+self.c)

# area=Rectangle(10,6,0,0,0)
# area.area()        
# area.perimeter()

# area=Square(0,0,0,8,0)
# area.area()        
# area.perimeter()

# area=Triangle(0,6,2,5,8)
# area.area()        
# area.perimeter()




#library management        
# books add
# books search
# delete
# l=["twilight","fivepoint someone","half girlfriend","two state"]
# class Library:
#     def __init__(self,books):
#         self.books=books
#     def menu(self):
#         print("Library books Menu:",self.books)
#         for i in self.books:
#             print("      *",i)
#         print("1-Add\n2-Search\n3-Delete")   
#     def lib(self):
#         user=("")
#         while user not in (1,2,3):
#             user=int(input("enter your choice :"))
#             if user not in  (1,2,3):
#                 print("invalid  ")  
# class Add(Library):
#     def __init__(self, books):
#         super().__init__(books) 
#     def add(self): 
#         self.user1=input("Enter books name :") 
#         self.books.append(self.user1)
#         print("you are enter :",self.user1)
#         for i in self.books:
#             print("*",i)
                  
# class Search(Library):
#     def __init__(self, books):
#         super().__init__(books)
           
#     def search(self):      
#         self.user2=input("search your book :") 
        
#         if self.user2 in self.books:  
#                 print("available")
#         else:
#             print("not found")         
# class Delete(Library):
#     def __init__(self, books):
#         super().__init__(books)
      
#     def delete(self):
#         self.user3=input("Enter the you want to delete :")
       
#         if self.user3 in self.books:
#                 self.books.remove(self.user3)
#                 print("deleted") 
#         else:
#             print("something wrong")     
#         for i in self.books:
#             print("*",i)
# obj=Add(l)
# obj.menu()
# obj.lib()     
# obj.add()
# obj1=Search(l)
# obj1.search()
# obj2=Delete(l)
# obj2.delete()


# if obj.user1==1:
#     a=Add(obj.books)
#     a.user1=obj.user1 
#     a.add()
# elif obj.user2==2:
#     a=Search(obj.books)
#     a.user2=obj.user2
#     a.search()    
# elif obj.user3==3:
#     a=Delete(obj.books)
#     a.user3=obj.user3
#     a.delete()   





             #----POLYMORPHISM-----

#methods with same name and different behaviuor        
#mthod overloading(multiple methods with same name but different parameters) ,
# method overriding(it happens when a child class defines a method with the same name as a parent class)

#method overriding
# class parent:
#     def person_1(self):
#         print("class parent person_1 ")
#     def person_2(self):
#         print("class parent person_2")    
# class child(parent):
#     def person_1(self):
#         print("class child person_1 ")
#     def person_2(self):
#         print("class child person_2") 
# c=child()
# c.person_1()
# c.person_2()      


#method overloading
# class cal:
#     def add(self,n1,n2):
#         print(n1+n2)
#     def add(self,n1,n2,n3):
#         print(n1+n2+n3) 
#     def add(self,n1,n2,n3,n4):
#         print(n1+n2+n3+n4)
#     def add(self,n1,n2,n3,n4,n5):
#         print(n1+n2+n3+n4+n5)      
# sum=cal()
# sum.add(2,3,4,5,6)  



# class Transport:
   
#     def travel(self):
#         print()
# class Bus(Transport):
#     def travel(self):
#         print("Travelling on the road")   
# class Train(Transport):
#     def travel(self):
#         print("Travelling on the tracks")
# class Plane(Transport):
#     def travel(self):
#         print("travelling in the Air")
# obj=[Transport(),Bus(),Train(),Plane()]
# for i in obj:
#     i.travel()

            #-----Encapsulation------

#binding data and methods into a single variable
#access modifiers: 
    # private(two underscore,only accessible for parent class),
    # public,
    # protect(sigle underscore,accessible)

# class employee:
#     def __init__(self,name,designation,salary):
#         self.name=name
#         self.__designation=designation
#         self.__salary=salary
#     def display(self):
#         print( self.name,self.__designation,self.__salary)    
# emp=employee("Anu","HR",45000)        
# emp.display()


# class person:
#     def __init__(self,name,email,password):
#         self.name=name
#         self._email=email
#         self.__password=password
#     def display(self):
#         print( self.name,self._email,self.__password)    
# ob=person("Nihana","nihana789@gmail.com",278389)
# ob.display()        



#example for polymorphism and hybrid
# vehicle brand speed
# car fueltype
# electric battery capacity
# method drive 


# class Vehicle:
#     def __init__(self,brand,speed):
#         self.brand=brand
#         self.speed=speed
        
#     def drive(self):
#         print(self.brand,"Travelling on the road")
# class Car(Vehicle):
#     def __init__(self, brand, speed,fuel):
#         super().__init__(brand, speed)
#         self.fuel=fuel
#     def drive(self):
#         print(self.brand,self.speed,self.fuel)            
# class ElectricCar(Vehicle):
#     def __init__(self, brand, speed,battery):
#         super().__init__(brand, speed)
#         self.battery=battery
#     def drive(self):
#         print(self.brand,self.speed,self.battery)    
# Vehicle("Skoda","Tesla").drive()
# obj=Car("Skoda","200km/h","petrol")
# obj.drive()        
# obj=ElectricCar("Tesla","260km/h","78kWh")
# obj.drive()




# a=input("enter a string :")

# def vowel():
#     b=0
#     vow="AEIOUaeiou"
#     for i in a :
#         if i in vow:
#             b+=1
#     print(b)
# vowel()        
    

