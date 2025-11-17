a=10
print(type(a))  #identify type of a variable

x=30
b=str(x)         #using constructer can convert int to str
print(type(b))

y="10"
z=int(y)
print(type(z))

x=30
b=float(x)
print(type(b),b)

a="nihana"
print(a[2],a[4])
print(a[:-1])
print(a[2:7])
print(a[::-1])           #reverse

name=input("enter your name:")
print("name is:",a)


name1=input("enter name1:")
name2=input("enter name2:")
print(name1+name2)

n=input("enter a string:")
rev=n[::-1]
print(rev==n)           #palindrome

                     
                     #----------string methods------

    #replace
name="hey"
print(name.replace("y","lo"))

     #count
name="helllo"
print(name.count("l"))  #6

      #length
print(len(name))      

       #find
print(name.find("e"))  


name="string" 
print(name.upper())   #o/p--->  STRING   
print(name.lower())           #string
print(name.capitalize())      #String

print(name.strip("g"))  #remove any space or letters from name (strin)


           #----------data structure-----

#LIST

x=[2,3,4,6,7]          
print(x)                 #len()
print(len(x))
print(x[-1])             # print last value

x=[3,5,2,6,7]            
x.sort()                #sort() ascending order
print(x)

x.sort(reverse=True)    #descending order
print(x)

x=[1,3,5,2,6,1,7]  
x.reverse()
print(x)                   #reverse()

print(x.count(1))          #count()

x=[1,3,5,2,6,1,7]  
x.append(20)              #append()       add value to last position
print(x)                

x=[1,3,5,2,6,1,7]  
x.insert(1,20)            #insert()       add value to specific index
print(x) 

x.extend([20,21,22])      #extend()        add multiple values

x=[1,3,5,2,6,1,7]  
x[2]=10                 #replace a value
x.remove(1)             #remove()
print(x)                 


x=[1,3,5,2,6,1,7]  
x.pop()                 #pop() remove item
print(x)

list1=[]
list1=input("enter values:")
print(list1)

#nested list

# nested list : a list inside of another list
fruits=["apple","orange",[1,2,3,[5,6,7]]]
print(fruits[2][2])           #o/p 3       
print(fruits[2][3][0])        #o/p 5  

x=[1,2,3,3,3,3,4]   #concatinate two list
y=[0,5,6,7,8]
x.extend(y)
print(x)


#TUPLE

x=(1,2,3,4)
print(len(x))

x=(1,2,3,3,3,3,4)
print(x.count(3))

x=(1,2,3,3,3,3,4)
print(x.index(3))


x=(1,2,3,3,3,3,4)
y=(0,5,6,7,8)
print(x+y)

#convert tuple into list
x=("ford","mahindra","tata")
d=list(x)
d[1]="yamaha"
x=tuple(d)
print(x)


#SET

set1={2,4,5,3,6}
print(type(set1))

set1={1,2,3,5}
set2={5,6,7,8}
print(set1.union(set2))          #union()  not allowed duplicates  {1,2,3,5,6,7,8}
print(set1+set2)

print(set1.intersection(set2))   #intersection() print common element   {5}
print(set1&set2)

print(set1.difference(set2))     #difference()    {1,2,3}
print(set1-set2) 
print(set2-set1)                 #{6,7,8}

set1={1,2,3,5}
print(sum(set1))                  #sum() of set elements
print(set1.clear(),set1)          #clear() set

set1={1,2,3,5}
set1.pop()
print(set1)                       #pop()  {2,3,5}
print(len(set1))                  #len()

s1={1,2,3,4}
s1.add(6)                         #add()
s1.update({7,8,9})                #update() add multiple elements
print(s1)


s2={"C","D","E","F"}
print("F" in s2)                 #check an element


#DICTIONARY

person={"name":"Anu","age":22,"city":"calicut"}
print("Age",person["age"])
print("Age",person.get("age"))                    #get()

person={"name":"Anu","age":22,"city":"calicut"}
person["name"]="nihana"
person.update({"vehicle":"car"})                  #update()    
person.pop("city")                                #pop()
print(person)

person.clear()                                    #clear()


#nested dictionary
student={"name":"anu","age":17,"mark":{"English":100,"Maths":200,"Chemistry":200}}
print(student["mark"]["Maths"])
