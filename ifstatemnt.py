user=int(input("enter your age:"))
if user>18:
    print("able to vote")
else:
    print("not able to vote")


#odd or even

num=int(input("enter number:"))
if num %2==0:   
    print("even")
else:
    print("odd")     



#grade

mark=int(input("Enter your mark:"))
if mark>90:
    print("A+")
elif mark>=80:
    print("A")
elif mark>=70:
    print("B+")
elif mark>=60:
    print("B")
elif mark>=50:
    print("C+")
else:
    print("you are failed")



#day
num=int(input("Enter a number 7-0 :"))
if num==1:
    print("Sunday")
elif num==2:
    print("Monday")  
elif num==3:
    print("Tuesday")        
elif num==4:
    print("Wednesday")    
elif num==5:
    print("Thursday")    
elif num==6:
    print("Friday")    
elif num==7:
    print("Saturday")
else:
    print("invalid")    


#nested if
num=int(input("Enter a number  :"))
if num>0:
    if num%2==0:
        print("even")
    else:
        print("odd")
else:
    print("invalid")           



exp=int(input("Enter yr year of exp:"))
sal=int(input("Enter yr salary:"))
if exp<5:
    print("no increment")
   
else:
     new=exp/100*sal
     print(sal+new)