            #-------vowels---------

# user=input("Enter a letter:")
# if  user in"AEIOUaeiou" :
#     print(user,"is vowel")
# else:
#     print("non")     



# exp=int(input("Enter yr year of exp:"))
# sal=int(input("Enter yr salary:"))
# if exp<5:
#     print("no increment")
   
# else:
#      new=exp/100*sal
#      print(sal+new)



        #----multiplication table-----

# u=int(input("Enter a number:"))
# for i in range(1,11):
#     print(u,"*",i,"=",u*i)



# u=input("enter a string : ")
# for i in u:
#     print(i)


           #---reverse string------

# s=input("enter a string : ")
# l=len(s)
# for i in range(l-1,-1,-1):
#     print(s[i])

            #or

# s="hello"
# r=""
# for i in s:
#     r=i+r
# print(r)    


#  *pyrmd
# for i in range(1,6) :
#      print(i*(" * "))
     


#print numbers from 1 to 50 where number divisble by 7
# for i in range(1,50):
#      if i%7==0:
#           print(i)
     

          #--------prime number------

# for i in range(2,100):
#      count=0
#      for j in range(1,i+1):
#           if i%j==0:
#                count+=1
#      if count==2:          
#           print(i)


# a=int(input("enter num:"))
# for i in range(3,11):
#      if a%i==0 and a!=i:
#           print(a,"not prime")
#           break
#      else:
#           print(a,"prime")
#           break


         #------armstrong numbers-----

# a=int(input("enter a number:"))
# l=len(str(a))
# sum=0
# for i in str(a):
#      sum+=int(i)**l         
# if a==sum:
#      print("armstrong")     
# else:
#      print("not armstrong")


         #------age-------

# a=[33,5,25,15,65]
# for i in a:
#      if i < 13:
#           print(f"{i} years old: child")
#      elif 13<=i<=19:
#           print(f"{i} years old: teen")
#      elif 20<=i <=59:
#           print(f"{i} years old: adult")
#      else:
#           print(f"{i} years old: senior")


# -----factorial----

# n=int(input("enter:"))
# i=1
# sum=1
# while i<=n:
#      sum*=i
#      i=i+1
# print(sum)     
     

                
#------fibonacci-----
     
# a=-1
# b=1
# sum=0
# while a<50:
#      sum=a+b
#      a=b
#      b=sum
#      print(sum)



#         * * *
#         *   *
#         * * *

# for i in range(0,3):
#    for j in range(0,3):
#       if i==0 or i==3-1 or j==0 or j==3-1:
#           print( "*", end=" ")
#       else :
#           print(" ",end=" ")
#    print()     

# for i in range(0,3):   
#     for j in range(0,3):
#         print  (" * ",end=" ")
#     print()       
     



