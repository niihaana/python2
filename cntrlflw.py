#CONDITIONAL STATEMENTS

#if
a=20
b=30
if a>b:
    print("b is greater")
else:
    print("a is greater")


num=int(input("enter number:"))
if num %2==0:   
    print("even")
else:
    print("odd")     


#elif
num= int(input("Enter a number:"))
if num>0:
    print("positive")
elif num<0:
    print("negative")
else:
    print("zero")



#SWITCH STATEMENT

day=int(input("Enter :"))
match(day):                         #match()
    case 1:
        print("Sunday")
    case 2:
        print("Monday")
    case 3:
        print("Tuesday")
    case 4:
        print("Wednesday")
    case 5:
        print("Thursday")
    case 6:
        print("Friday")
    case 7:
        print("Saturday")
    case _:
        print("invalid")


#LOOPING STATEMENT

#for loop

#syntax  :  for variable condition: 
#                 statement
sum=0
for i in range(1,101):
    sum=sum+i
print(sum)    


      #------cube-----
for i in range(1,11):
    print(i**3)

        #print even number
for i in range(1,51):
    if i%2==0:
        print(i)
        
        #print odd number
for i in range(1,51):
    if i%2==1:
        print(i)


fruits=["apple","mango","kiwi"] 
for x in fruits:
    if x=="apple":
        print(x)        


fruits=["apple","mango","kiwi"] 
c=len(fruits)
for i in range(c):
    print(i,fruits[i])

    
#-----While loop-----

sum=0
i=1
while i<=5:
    sum+=i
    i+=1
print(sum)   





#----jumping statements-------

# 1-break
# 2-continue
# 3-pass
    
for i in range(1,11):
    if i==5:
        break
    print(i)


name="nihana"
for i in name:
    if i=="a":
        continue
    print(i)    


