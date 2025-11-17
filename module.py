import statistics
import random
import math
#file import
import functn
import os
import re


#--mean()--
# l=[2,4,5,6,8]
# x=statistics.mean(l)       #sum/totnum
# print(x)

# #--median()--
# l=[2,4,5,6,8]
# x=statistics.median(l)     #print middle value
# print(x)

# #--mode--()
# l=[2,4,8,5,6,6,8,8]       #print common element
# x=statistics.mode(l)
# print(x)


# l=[2,4,5,6,7,8,10]
# r=random.choice(l)       #random.choice()
# print(r)


# r=random.randrange(1000,9999)       #random.randrange()
# print(r)

# l=[2,4,5,6,7,8,10]
# random.shuffle(l)       #shuffle()
# print(l)

            #---math----
# a=9
# print(math.sqrt(a))    #sqrt

# print(math.pow(5,3))   #pow

# print(math.factorial(5))    #factorial

#function call from another file 
# functn.fact(5)


#create a list of 7 numbers
# find the mean and median  of the list
#create a module named user module and another module my module
#create a function in user module call it in my module  (using return) 

# l=[2,3,4,5,6,7,8]
# print(statistics.mean(l))
# print(statistics.median(l))
 

        #--sum of list elements----
# l=[]
# sum=0
# for i in range(1,6):
#     a=int(input("Enter elements :"))
#     l.append(a)
#     sum+=a
# print("average is :" ,sum/len(l))



        #---target number---
# l=[2,5,8,9,4,3]
# t=13
# c=len(l)
# for i in range(c):
#     for j in range(c):
#         if l[i]+l[j]==t:
#             print(l[i],l[j])
    



                #---EXCEPTION HANDLING----


# try and catch - program continue running even when an error occurs

# try:                   #used to test a block of code for errors  
#     a=20                 
#     b=0
#     print(a/b)
# except:                 
#     print("zero division error")    #if an error occurs inside of the try,python jumps to the except block
# else:
#     print("no error")    # there is no error in except then print else part
# finally:
#     print("success")    # always print
# print("hello")    


# try:
#     a="20"              #type error
#     b=10
#     print(a/b)
# except ZeroDivisionError:
#     print("Zero Division Error")
# except TypeError:
#     print(" type error")
# else:
#     print("no error")
# finally:
#     print("finished")


# try:
#     x=int(input("Enter the number"))

#     y=4
#     print(x/y)
# except TypeError :
#     print("type error")
         

# try:
#     x=int(input("Enter the number"))
#     print("you entered :",x)
# except ValueError:
#     print("Error:please enter a valid number!")    
# else:
#     print("no error")



                #---FILE HANDLING----


#CRED operation(create ,read,edit,delete)

# a=open("heyy.txt","r")
# print(a .read())          #read file  heyy.txt


# a=open("heyy.txt","w")
# print(a.write("hello nihana"))    #write  it overwrites old content 
# a.close()


# a=open("heyy.txt","a")
# print(a.write(" good morning"))     #append  it add text to the last position
# a.close()

#---delete import os--

# if os.path.exists("heyy.txt"):
#     os.remove("heyy.txt")
# else:
#     print("file not found ")    


# a=open("file.txt","a")
# print(a.write(" good morning"))    #file create and print the text 
# a.close()


# path=input("enter the path: ")
# a=open(path,"a")
# print(a.write(" how are you?"))
# a.close()


        #----REGEX Regular expressions----


# import re  
# match , search ,find all  
    
# text="in python regular expressions"
# pt="in"
# if re.match(pt,text):               #match()
#     print("correct")
# else:
#     print("incorrrect")    


#check email valid or not

# email=input("enter your email: ")
# pt="[a-z A-Z 0-9]+@[a-z+.(com|in|edu)]"
# if re.match(pt,email):
#     print("valid")
# else:
#     print("invalid")  


#password

# psswrd=input("enter your password: ")
# pt="^[a-z A-Z 0-9]+[@#$&*]+[a-z A-Z 0-9]{8,}$"
# if re.match(pt,psswrd):
#     print("valid")
# else:
#     print("invalid")    



# text="The python regular expressions"
# pt="The"
# print( re.search(pt,text))             #search()
 

# text="on python regular expressions"
# pt="on"
# print( re.findall(pt,text))               #findall()
 

#  \w  allow letters
#  \d  allow digits
#   ^  represents start a pattern
#   $  end a pattern


                #---DIRECTORY HANDLING(folder)----


# os.mkdir("folder")    #make a directory mkdir
# print(os.getcwd())    #current working directory
# print(os.chdir())     #change directory
# print(os.listdir())   #list files        
# os.makedirs("folder/nihana/heeyy")      #make sub directory
# os.rmdir("folder/nihana/heeyy")         #remove directory
# os.rename("folder","new_folder")        #rename folder name

