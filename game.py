import random
words=["rock","paper","scissor"]
computer=random.choice(words)
user=input("enter rock or scissor or paper :")
print(f"you choose :{user}")
print(f"computer choose :{computer}")
if user==computer:
    print("tie")
elif  ( user=="rock" and computer=="scissor") or\
      (user=="paper" and computer=="rock") or\
      (user=="scissor"and computer=="paper"):
    print("you win")  
elif user in words:       
# elif  (computer=="rock" and user=="scissor") or\
#       (computer=="paper" and user=="rock") or\
#       (computer=="scissor"and user=="paper"):
     print("computer win") 
else:
    print("invalid input")



#calculator
l={1:"+",2:"-",3:"*",4:"/"}
user=int(input("enter num1 :"))   
user1=int(input("enter num2 :"))   
oprt=int(input("enter operator :"))  
if oprt == 1:
    print(user+user1)
elif  oprt== 2:
    print(user-user1)   
elif oprt == 3:
    print(user*user1)     
elif oprt == 4:
    print(user/user1)   
else:
    print("none")     