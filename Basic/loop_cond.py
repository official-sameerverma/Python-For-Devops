# # table of user enter number
# num=int(input("Enter the number: "))
# count=1
# while(count<=10):
#     print( f"{num} x {count} = ", num*count)
#     count+=1

# # first 50 natural number
# num=1
# while (num<=50):
#     print (num)
#     num+=1

# # sum of first 10 number
# num=1
# sum=0
# while (num<=10):
#     sum+=num
#     num+=1
# print(sum)

# #square of numbers from 1 to 10
# for i in range(1,11):
#     print(i**2)
    
# even number from 1-100
# for i in range(1,101):
#     if  i%2==0:
#         print(i)

# # factorial of given number
# num=int(input("Enter the number: "))
# fact=1
# for i in range(1,num+1):
#     fact*=i
# print(fact)

# # enter letters of the string
# string=input("Enter the string: ")
# for i in string:
#     print(i)


# # even odd
# num=int(input("Enter the num: "))

# if num%2==0:
#     print(num, "is even")
# else:
#         print(num, "is odd")
    

# # checking leap year
# year=int(input("Enter the year: "))

# if (year%4==0) and (year%100!=0):
#     print("its a leap year")
# elif (year%400==0):
#     print("its a leap year")
# else:
#     print("its a not leap year")

# # check single-digit, double-digit, more
# num=int(input("Enter the num: "))
# temp=num
# count=0
# while temp>0:
#     rem=temp%10
#     temp//=10
#     count+=1

# if count==1:
#     print(num," is single digit.")
# elif count==2:
#     print(num," is double digit.")
# else:
#     print(num," is more than double digit.")
    
# # checking tne enter values is digit , upercase lowecase
# string=input("Enter the string: ")

# if string.isdigit():
#     print("Enter value is digit")
# elif string.isupper():
#     print("Enter value is uppercase")
# elif string.islower():
#     print("Enter value is lower")
# else:
#     print("mixed")

