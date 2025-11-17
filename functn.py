# def hello(name):
#     print("hello")
# hello()    

# def my_func():
#     a=int(input("enter  the number: "))
#     b=int(input("enter  the number: "))
#     print(a+b)
# my_func()    


        #-----factorial------

# def fact():
#     n=int(input("enter:"))
#     i=1
#     sum=1
#     while i<=n:
#          sum*=i
#          i=i+1
#     print(sum)     
# fact()        


# a=50
# def sum(x,y): # ----> parameter
#     print(x+y)
# sum(a,10)      #----> arguments


# def s(x,y):
#     print(x+y)
# s(5,10)    

# pass1="1234"
# pass2=input("enter password: ")

# def check(pass1,pass2):
#     if pass1==pass2:
#         print(" correct password ")
#     else:
#         print("incorrect password")
# check(pass1,pass2)            
    

#write a function to the square of the number

# num=int(input("enter a number: "))
# def sqr():
#     print(num*num)
# sqr()    
    


#count number of vowels in a string using function

# a=input("enter a string :")

# def vowel():
#     b=0
#     vow="AEIOUaeiou"
#     for i in a :
#         if i in vow:
#             b+=1
#     print(b)
# vowel()        


        #-----global and local variable-----

# a=input("enter a string :")
# def vowel():
#     global b                #global
#     b=0
#     vow="AEIOUaeiou"
#     for i in a :
#         if i in vow:
#             b+=1
#     print(b)
# vowel()        

# def myfunc():
#     print(b)
# myfunc()    


        #--------lambda function-------
# x=20
# y=30
# func=lambda a,b:a+b
# print(func(x,y))


#creat a lambda function to calculate the square of a number

# x=int(input("enter: "))
# myfunc=lambda:x**2
# print(myfunc())


        #----defualt argument----

# def person(name="nihana"):
#     print("hello",name)
# person() 


# def person(name="nihana"):
#     print("hello",name)         #over-write variable
# person("aaaa")                  #o/p hello aaaa

        #-----arbitary argument----

# def person(*name):               #stores like tuple  " * "
#     print("hello",name)
# person("nihana","nahada","nasri") 

        #-----keyword argument-----

# def numbers(**num):              #stores like dictionary  "  **  "
#     print(num)
# numbers(a=10,b=20,c=30,d=40)    


            #----recursion-----

# n=int(input("Enter : "))
# def sum(n):
#     if n==1:
#         return 1
#     else:
#         return n+sum(n-1)
# print(sum(n))    


# n=int(input("Enter : "))

# def fact(n):
    
#     if n==0 or n==1:       
#         return 1
#     else:
#         return  n*fact(n-1)
# print(fact(n))    


