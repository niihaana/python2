# count
# length
# replace 2
# capitalize
# check a
# reverse

name=input("enter your name:")
print(name.count("n"))
print(len(name))
x=name.replace("h","g")
print(x)
print(name.capitalize())
print(name.find("a"))
print(x[::-1])


x=40
y=50
x,y=y,x
print(x,y)   #swap two numbers


list1=[]
list1=input("enter values:")
print(list1)


#list string items 
#replace 2nd position
#add one item
#remove one item
#count repeated value
#length of the string
#add new element to 3rd index
#reverse list

list2=["apple","orange","mango","grapes","papaya","apple"]
print(list2)
list2[2]="pineapple"
print(list2)
print(list2.append("watermelon"),list2)
print(list2.remove("grapes"),list2)
print(list2.count("apple"))
print(len(list2))
list2.insert(3,"cherry")
print(list2)
list2.reverse()
print(list2)


list3=["apple","orange","mango","grapes","papaya","apple"]
print(list3[0],list3[-1])
list3[5]="jackfruit"
print(list3)
print(list3.remove("jackfruit"),list3)
list3.insert(4,"blueberry")
print(list3)
print(len(list3))



#find the largest number in the tuple
#change an element in the tuple 
x=(3,5,4,7,2,9)
largest=max(x)
print(largest)
smallest=min(x)
print(smallest)
list1=list(x)
list1[2]=8 
x=tuple(list1)
print(x)



#another method
x=[3,5,4,7,2,9]
x.sort()
print(x[-1])
x.sort(reverse=True)
print(x[-1])



#create two set of letters
#performe set operations intersection,union,difference
s1={"A","B","C","D","f"}
s2={"C","D","E","F"}
print(s1.union(s2))
print(s1.intersection(s2))
print(s1.difference(s2))



#create a dictionary of employee details with keys(id,name,age,salary,post)
#print employee name and salary
employee={"id":2345,"name":"Arun","age":28,"salary":25000,"post":"manager"}
print(employee["name"],employee["salary"])
                #or
print(employee.get("name"),employee.get("salary"))




a=int(input("enter num1:"))
b=(input("enter num2:"))
print(a+int(b))

techolas={"place":"mavoor rd","fee structure":{"data analytics":35000,
                                               "digital marketing":45000,
                                               "bussiness analytics":40000}}
print(techolas["fee structure"]["digital marketing"])



pwd=1432
user=int(input("enter the password="))
if pwd==user:
    print("success")
else:
    print("failed")




