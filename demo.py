# print("hello")
num=2
# print("name-Elwin")
# print("age-33")
# print("course-AI-ML")
 
# !=================================
### *==== PYTHON VARIABLES ==== ###
# !=================================

# name="Elwin vinod"
# age=30
# place="kazhakkoottam"
# course="Ai-Ml"
# print("Name-",name)
# print("Age-",age)
# print("Place-",place)
# print("Course-",course)
 ## *=============()

# name="malu"
# print(name)

# name="neenu"
# print(name)
#!============================================
# !====OPERATORS======
#!============================================

# num1=5
# num2=2
# print("sum=",num1+num2)
# print("diff=",num1-num2)
# print("mul=",num1*num2)
# print("div=",num1/num2)
# print("remainder=",num1%num2)
# print("floor dividor",num1//num2)
# print("exponent=",num1**num2)
#!============================================
## !=======input functions===========
#!============================================
# num1= input("enter the  first number-")
# print(num1)

# num1= int (input("enter the  1st number-"))
# num2= int (input("enter the  2nd number-"))
# print("sum=",num1+num2)
# print("diff=",num1-num2)
# print("mul=",num1*num2)
# print("div=",num1/num2)
# print("remainder=",num1%num2) 
# print("floor dividor=",num1//num2)
# print("exponent=",num1**num2)
#!============================================
###  !========DATATYPE=======
#!============================================

# print(type(True))
# num1="sinu"
# num2="minu"
# print(num1+num2)

# num1=8
# num2="chinnu"
# print(num1*num2)

# num1="neenu"
# num2="chinnu"
# print(num1-num2)
#!============================================
###!=====boolean===(true=1,false=0)
#!============================================
# num1=True
# num2=True
# print(num1+num2)
# print(num1*num2)
# print(num1-num2)

#!=============

# num1=True
# num2=False
# print(num1+num2)
# print(num1*num2)
# print(num1-num2)


#!============================================
####!====Relational Operators======(output is either true or false)
#!============================================

# num1=5
# num2=3
# print(num1>num2)
# print(num1<num2)
# print(num1==num2)

# num1=int(input("enter 1st number-"))
# num2=int(input("enter 2st number-"))
# print(num1>num2)
# print(num1<num2)
# print(num1==num2)
# print(num1!=num2)
# print(num1>=num2)
# print(num1<=num2)

#!============================================
##!=======ASSIGNMENT OPERATORS========
#!============================================


# num=7
# num+=3
# print(num)

# num=7
# num-=3
# print(num)

# num=7
# num*=3
# print(num)

# num=7
# num%=3
# print(num)

# num=7
# num//=3
# print(num)

# num=7
# num**=3
# print(num)
#!============================================
#!=========assignment operator====#
#!============================================

# a=3
# b=7
# num1=a>b
# num2=a<b
# num3=a==b
# num4=a!=b
# print(num1)
# print(num2)
# print(num3)
# print(num4)
#!============================================
#****=====LOGICAL OPERATORS======
#!============================================
# 
# a=3
# b=5

# print(a>b and b>a)
# print(a>b or b>a)
# print(not(a>b))
#!============================================
#!=====MEMBERSHIP OPERATORS====
#!============================================ 
# fruits=["apple","orange","mango"]
# print("apple" in fruits)
# print("grapes" in fruits)
# print("mango" not in fruits)
# print("guva" not in fruits)

#!============================================
##*****=====IDENTITY OPERATORS=====
#!============================================
# a="apple"
# print( a is "apple")
# print(a is not "apple")
#!============================================
###!========identity operator example============
#!============================================
# x=[3,4,6]
# y=[2,5,7]
# z=x
# print(x is y) 
# print(z is x) 
# print(x is not y) 
# print(z is  not y) 
#!============================================
####!=======qus====
#!============================================
# r=int(input("enter the radius="))
# area=3.14*r*r
# print("Area of circle=",area)

##*====value swapping=====
# num1=int(input("enter the 1st num="))
# num2=int(input("enter the 2st num="))
# num1,num2=num2,num1
# print(num1,num2)
#!============================================
##!!!=====remainder======
#!============================================

# num1=int(input("enter the 1st num="))
# num2=int(input("enter the 2nd num="))
# R=num1%num2
# print("Remainder=",R)
#!============================================
#!=======conditional statements(if/else)
#!============================================
# age=15
# if age>=10:
#     print("eligible")
#!============================================
##*======even or odd====
#!============================================
# num=int(input("enter the number="))
# if num%2==0:
#    print("number is even")    
# else:
#     print("number is odd")

#!============================================
##****====if-elif-else======
#!============================================
# mark=int(input("enter the mark="))
# if mark>=90:
#     print("gade Is A")
# elif mark>=80:
#     print("grade is B")
# elif mark>=70:
#     print("grade is C")
# elif mark>=60:
#     print("grade is D")
# else:
#     print("not eligible")
#!============================================
###!====find string read and check condition=====
#!============================================
# color=input("enter the color-")
# if color=="green":
#     print("car is allowed to go")
# elif color=="yellow":
#     print("car has to wait")
# elif color=="red":
#     print("car has to stop")
# else:
#     print("unrecognised signal")
#!============================================
#***==grade===qus
#!============================================
# grade=input("enter the grade=")
# if grade=="A":
#      print("OUT STANDING")
# elif grade=="B":
#     print("EXCELLENT")
# elif grade=="C":
#     print("VERY GOOD")
# elif grade=="D":
#    print("GOOD")
# elif grade=="E":
#     print("SATISFACTORY")
# else:
#     print("unrecognised")
#!============================================
##!!!!===NESTED CONDITION=====
#!============================================
# age=24
# has_id=False
# if age>=18:
#    if has_id:
#       print("entry allowed")
#    else:
#       print("identity card required")
# else:
#    print("age requirment not met")
#!============================================   
##*====combining condition=======
###!++AND ===condition
#!============================================
# maths=70
# science=45
# if maths>=50 and science>=50:
#     print("pass")
# else:
#     print("fail")
#!============================================
##!!!OR ===CONDITION====
#!============================================
# maths=70
# science=45
# if maths>=50 or science>=50:
#     print("pass")
# else:
#  print("fail")
#!============================================
##!!=====not condition====
#!============================================
# is_raining=False
# if not is_raining:
#     print("go out side")
# else:
#     print("stay home")
#!============================================
##****====positive negative numbers======
#!============================================
# num=int(input("enter the number-"))
# if num>0:
#     print("positive number")
# elif num<0:
#     print("negative number")
# else:
#     print("zero")
#!============================================
##!====Largest of three numbers====
#!============================================
# num1=int(input("enter the 1st number-"))
# num2=int(input("enter the 2nd number-"))
# num3=int(input("enter the 3rd number-"))
# if num1>num2 and num1>num3:
#     print("greatest num-",num1)
# elif num2>num1 and num2>num3:
#     print("grestest num-",num2)
# else:
#     print("greatest num-",num3)
#!============================================
###!!!!=====salary withyear experience=====
#!============================================
# salary=int(input("enter your current salary-"))
# experience=int(input("enter your current experience-"))
# if experience>10:
#     bonus=10000
#     print("current salary=",salary+bonus)
# elif experience>5:
#     bonus=5000
#     print("current salary=",salary+bonus)
# elif experience>3:
#     bonus=3000
#     print("current salary=",salary+bonus)
# else:
#     print(salary)
#!============================================
####!====vowvel=====
#!============================================
# letter=(input("enter the character-"))
# if letter=="a":
#    print("vowvel")
# elif letter=="e":
#    print("vowvel")
# elif letter=="i":
#    print("vowvel")
# elif letter=="o":
#    print("vowvel")
# elif letter=="u":
#    print("vowvel")
# else:
#    print("consonant")
#!============================================
##!!!!======Number gussing game===without loop
#!============================================
import random
random.seed(45)
num=random.randint(1,10)
guess=int(input("guess a number between 1 to 10-"))
if guess==num:
   print("congratuation your guess is correct")
elif guess<num:
   print("your guess is to low")
else:
   print("your guess is high")
print("correct number is=",num)
