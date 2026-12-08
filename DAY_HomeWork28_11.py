# A TASK ON 28/11

# # '''
# # Write  a  function  to  print  mathematical  table  of  a  number

# # Let  input  be  7,
# # What  is  the  output ?  --->  7 * 1 = 7
# #                        						 7 * 2 = 14
# # 			  								 7 * 3 = 21
# # 												 .....
# # 											 7 * 10 = 70
# # '''
# # def  table(???):
# # 	 How  to  print  first  10  rows  of  table 
# # # End  of  the  function
# # How  to  read  table  number
# # How  to  print  the  table

# # def table(n):
# #     i=1
# #     while i<=10:
# #         print(n,"x",i,"=",n*i)
# #         i=i+1
#     #     # for i in range(1,11):
#     #         c= n,"x",i,"=",n*i
#     #     i=i+1
#     # return c


# # n=int(input("Enter any Table:"))
# # result=table(n)
# # #print("The Table of",n,"is",result)



# '''
# # Write  a  program  to  print  each  digit  of  the  number  in  words

# # Let  input  be  9247
# # What  is  the  output ?  ---> Nine  Two  Four  Seven
# # '''
# def  words(str):
# 	How  to  return  each  digit  of  number  in  words
# # End  of  the  function	
# How  to  read  number
# How  to  call  words()  function
# How  to  print  the  result

# def words(str):
#     digit_words=["Zero","One","Two","Three","Four"
#                     ,"Five","Six","Seven","Eight","Nine"]
#     result=" "
#     for digit in str(n):
#         result=result+digit_words[int(digit)]+" "
#     return result
# n=int(input("Enter the Numeric value:"))
# result=words(str)
# print("Number Name is:",result)



# Write  a  function  which  returns  True  if 
#  list  has   duplicate  elements  and  False  if  all  the  elements  are  unique
# def  has_duplicates(??):
# #     return  True  if  list  has   duplicate  elements  
# #     and  False  if  all  the  elements  are  unique
# # # End  of  the  function
# # How  to  read  list
# # How  to  call  has_duplicates()  function
# # How  to  print  the  result  i.e. True / False

# # def has_duplicates(n):
# #     b=set(n)
# #     print(b)
# #     if len(n)==len(b):
# #         return "There are No Duplicates",False
# #     return "Duplicates Found",True


# # n=eval(input("ENter the list"))
# # result=has_duplicates(n)
# # print("Status is:",result)


# Write  three  functions:
# a) first_element() :  Return  first  element  of  the  list  and  None  if  list  is  empty

# b) last_element() :  Return  last  element  of  the  list  and  None  if  list  is  empty

# c) middle_list() :  Return  list  of  all  elements  except  first  and  last  elements,  
# 						    return  None  if  list  is  empty   and  
# 							return  empty  list  if  list  has  two  elements
# '''
# def  first_element(???):
# 		How  to  return  first  element  of  the  list  and  None  if  list  is  empty
# def  last_element(???):
# 		How  to  return  last  element  of  the  list  and  None  if  list  is  empty		
# def  middle_list(???):
# 		How  to  return  list  of  all  the  elements  except  first  and  last  elements , 
# 		return  None  if  list  is  empty  and 
# 		return  empty  list  if  list  has  two  elements
# # End  of  the  function
# How  to  read  list
# How  to  call  first_element()  function
# How  to  call  last_element()  function
# How  to  call  middle_element()  function
# How  to  print  the  results

# def first_element(n):
#     if len(n)==0:
#         return None
#     else:
#         return n[0]
# def Middle_element(n):
#     if len(n)==0:
#         return None
#     else:
#         return n[1:-1]

# def Last_element(n):
#     if len(n)==0:
#         return None
#     else:
#         return n[-1]

# n=eval(input("Enter List:"))
# a=first_element(n)
# b=Middle_element(n)
# c=Last_element(n) 
# print("First Element",a)
# print("Middle ELement",b)
# print("Last ELement",c)


# # Write  a  function  for  string  length  without  using  len()  function
# def  length(???):
# 	How  to  return  string  length  without  len()  function
# # length('Hyd')  --->
# How  to  read  string
# How  to  print  string  length

# def len_chr(n):#DEFIE
#     count=0
#     for ch in n:
#         count=count+1
#     return count
# n=eval(input("Enter Any input:"))
# result=len_chr(n)
# print("Result",result)


# # '''
# # Write  a  function  to  test  a  string  is  palindrome  (or)  not

# # What  is  a  palindrome  string  ?  ---> Input  string  and  reverse  string  should  be  the  same
# # '''
# # def  palin(???):
# # 	return   true  when  string  is  palindrome  and  False  otherwise
# # '''	
# # 1) palin('rama')  --->  false

# # 2) palin('madam')  --->  true
# # '''
# # How  to  read  string  
# # How  to  call  palin()  function
# # How  to  print  palindrome  (or)  not  palindrome  message

# def palin(n):
#     result=""
#     reverse=n[::-1]
#     if reverse==n:
#         return "True"
#     return "False"


# n=eval(input("Enter Any Input:"))
# result=palin(n)
# print("Result is",result)

# # # # def single_digit(n):
# # # #     while n>9:
# # # #         n=sod(n)
# # # #         return (n)
# # # # n=int(input("ENter any Input:"))
# # # # result=single_digit(n)
# # # # print(result)
# # # def sod(n):#199
# # #     sum = 0
# # #     while n > 0:#199>0--> true
# # #         digit = n % 10#--->199%10-->9
# # #         sum = sum + digit#0+9--->9
# # #         n = n // 10#199//10--->19
# # #     return sum


# # # def single_digit(n):
# # #     while n > 9:
# # #         n = sod(n)#
# # #     return n


# # # num = int(input("Enter Number: "))
# # # result = single_digit(num)
# # # print(result)


# # def palindrome(n):#121
# #         org=n#121
# #         rev=0
# #         while n>0:
# #             digit=n%10#121%10--->1
# #             rev=rev*10+digit# 0*10+1-->1
# #             n=n//10#121//10-->12
# #         if rev==org:
# #             return True
# #         else:
# #             return False
# # n=int(input("Enter Input"))
# # print(palindrome(n))


# # def perfct(n):
# #      sum=0
# #      for i in range(1,n):
# #         if n%i==0:
# #             sum=sum+i
# #      if sum==n:
# #         return "Perfect number"
# #      else:
# #         return"It is not a Perfect Number"

# # # n=int(input("Enter Input:"))
# # result=perfct(n)
# # print(result)


# # #  Write  a  program  to  print  all  perfect  numbers  between  1  and  n  and  how  many  are  they ?
# # #      Import  perfect()  function  defined  in   previous  program  but  do  not  rewrite  
# # from prac_hw_29_11 import perfct
# # n=int(input("Enter ANy Number"))
# # count=0
# # for i in range(1,n+1):
# #     if perfct(i)=="Perfect number":
# #         print(i)
# #         count=count+1
# # print("Total Perfect Numbers",count)

# # Write  a  function  to  test  a  number  is  armstrong  number  or  not
# #      Input : 153
# #      Output :  Armstring  becoz  1 ^ 3 + 5 ^ 3 + 3 ^ 3 = 153
     
# #      Input :  1234
# #      Output :  Not  armstring  becoz   1 ^ 4 + 2 ^ 4 +  3 ^ 4 + 4 ^ 4 = 1 + 16 + 81 + 256 = 354



# # def armstrong(n):
# #     original=n
# #     digits=len(str(n))
# #     sum=0
# #     while n>0:
# #         digit=n%10
# #         sum=sum+digit**digits
# #         n=n//10
# #     if original==sum:
# #         return"Armstrong"
# #     else:
# #         return"Not an Armstrong"

# # n=int(input("Enter Input"))
# # result=armstrong(n)
# # print("Armstrong is:",result)


# # #  Write  a  program  to  print  all  armstrong  numbers  between  1  and  1000  and  how  many  are  they ?
# # #      Import  armstrong()  function  defined  in   previous  program  but  do  not  rewrite    
     
# # from prac_hw_29_11 import armstrong
# # n=int(input("ENter ANy input"))
# # if sum==n:
# #     print(sum)
# #     print("Armstrong number")
# # else:
# #     print("It is not an Armstrong")

# # Write  a  function  to  test  a  number  is  perfect  square  or  not
# #      Input :  36
# #      Output : Perfect  square  becoz  6 ^ 2 = 36
     
# #      Input :   35
# #      Output : Not  a  perfect  square 

# # def sqrt(n):
# #     original=n
# #     for i in range(1,n):
# #         if i*i==n:
# #             return"it is square"
# #     return"it is not a square"
# # n=int(input("Enter Input"))
# # result=sqrt(n)
# # print(result)


# # Write  a  function  for  n!
# #      Formula  for  n!  :  1 * 2 * 3 *  ....  * n
# #      Input : 5
# #      Output : 120


# # def factorial(n):
# #     factorial=1
# #     for i in range(1,n+1):
# #         factorial= factorial*i
# #     return factorial
# # n= int(input("Enter Input:"))
# # result=factorial(n)
# # print(result)


# # from prac_hw_29_11 import factorial
# # n=int(input("Enter ANy number"))
# # for i in range(1,n+1):
# #     result=factorial(n)
# #     print(i,"!",result)


# #   Write  a  function  to  return  absolute  value  of  a  number  without  using  abs()  and   fabs()
# #        Input : -25
# #        Output :  25
       
# #        Input :  72
# #        Output :  72

# # def aws(n):
# #     if n<0:
# #         return -n
# #     else:
# #         return n
# # n=int(input("Enter Number:"))
# # result=aws(n)
# # print(result)



# #  Write  a  functon  to  return  square  root  of  a  number  without  using  sqrt()  , pow()  and  **  operator
# #        Input : 6.25
# #        Ouput : 2.5


# # def sqrt(n):
# #     i=0.0
# #     while i*i<n:
# #         i=i+0.01
# #     return round(i,2)

# # n=float(input("ENter Input"))
# # result=sqrt(n)
# # print("Square root",result)






# #  Write  a  function  to  convert  binary  number  to  decimal  number
#     #    Input :  110101
#     #    Output :  53

#     #    Input :  12010
#     #    Output : Invlaid  binary  number (due  to  2)

# # def binary(n):
# #     digit=0
# #     power=0
# #     decimal=0
# #     while n>0:
# #         digit=n%10
# #         if digit>1:
# #             return "Invalid binary number"
# #         decimal=decimal+digit*(2**power)
# #         power=power+1
# #         n=n//10
# #     return decimal
# # n=int(input("Enter Binary Number"))
# # result=binary(n)
# # print("Decimal Number is",result)


# # Write  a  function  to  convert  decimal  number  to  binary  number
# #       Input :  25
# #       Output :  11001

# def deci_to_bin(n):#53
#     binary=" "# initially created a str
#     while n>0:# 53>0 then True
#         digit=n%2# digit= 53%2---->26 and remainder 1
#         binary=str(digit)+binary#  1 stored in binary
#         n=n//2#26
#     return binary

# n=int(input("Enter Decimal Number"))
# result=deci_to_bin(n)
# print("Binary Number is:",result)





# def palindrome(n):
#     org=n
#     rev=0
#     while n>0:
#         digit=n%10
#         n=n//10
#         rev=rev*10+digit
#     if rev==org:
#         return True
#     else:
#         return False
# n=int(input("Enter Input:"))
# print(palindrome(n))


# # num=int(input("Enter Any Number:"))
# # factorial=1
# # for i in range(1,num+1):
# #     factorial=factorial*i
# # print('Factorial of:',num,'is',factorial)

# # import fact()
# # num=int(input("Enter in input"))
# # i=1
# # factorial=1
# # while i<num:
# #     for i in range(1,num+1):
# #         i=i+1
# #         factorial=factorial*i
# #     #i=i+1
# #     print("Factorial of",factorial)



#     # Write  a  function  to  return  largest  of  two  numbers.
#     #    Use  the  function  to  determine  largest  of  three  numbers
#     #    Input :  10 , 20 , 15
#     #    Output :  20
# def large(a,b):
#     if a>=b:
#         return a
#     else:
#         return b
# x=int(input("Enter Number:"))
# y=int(input("Enter Number"))
# z=int(input("Enter Number"))
# result=large(x,y)
# final=large(result,z)
# print("Largest",final)

# # 1. Print a message
# # Write a Python program to print Hello World.
# # print('Hello World')
# # 2. Add two numbers
# # # Write a program to accept two numbers from the user and display their sum.
# # a=int(input("Enter the input:"))
# # b=int(input("Enter the Input:"))
# # c=a+b
# # print("Sum:",c)
# # 3. Swap two numbers
# # Write a program to swap two numbers without using a third variable.
# # a=int(input("Enter the Input"))
# # b=int(input("Enter the Input"))
# # print("Before swapping","a:",a,"b",b)
# # a,b=b,a
# # print("After swapping ","a:",a ,"b:",b)
# # 4. Find the square
# # Write a program to accept a number and display its square.

# # a=int(input("Enter Number"))
# # c=a**2
# # print("Square of given Number:",c)
# # 5. Find the cube
# # Write a program to accept a number and display its cube.
# # num=int(input("ENter Input:"))
# # c=num**3
# # print("Cubic Number is:",c)
# # 6. Check even or odd
# # Write a program to check whether a given number is even or odd.
# # a=int(input("Enter Any Input:"))
# # if a%2==0:
# #     print("It is an Even Number")
# # else:
# #     print("It is Odd Number")

# # 7. Check positive, negative, or zero
# # Write a program to determine whether a given number is positive, negative, or zero.

# # n=int(input("ENter Any Number:"))
# # if n>0:
# #     print("It is Positive Number")
# # elif n==0:
# #     print("It is an Zero")
# # else:
# #     print("it is  Negative Value")
# # 8. Find the largest of two numbers
# # Write a program to accept two numbers and display the largest number.
# # x=int(input("Enter Input"))
# # y=int(input("Enter Input"))
# # if x>y:
# #     print("Largest element:",x)
# # elif x==y:
# #     print("Both are Equal")
# # else:
# #     print("Largest element",y)

# # # 9. Find the largest of three numbers
# # # Write a program to accept three numbers and display the largest number.
# # a=int(input("Enter Input:"))
# # b=int(input("Enter Input"))
# # c=int(input("Enter Input"))
# # if a>=b and a>=c:
# #     print("Largest element:",a)
# # elif b>=a and b>=c:
# #     print("Largest element:",b)
# # else:
# #     print("Largest element:",c)
    
# # # 10. Check eligibility to vote
# # # Write a program to accept a person's age and
# # #  check whether they are eligible to vote.

# # a=int(input("Enter Your Age:"))
# # if a>=18:
# #     print("YOu are eligible to vote")
# # else:
# #     print("You are not eligible to vote man!")

# # # 11. Check divisibility
# # # Write a program to check whether 
# # # a given number is divisible by both 5 and 10.
# # x=int(input("Enter Any number"))
# # if x%5==0 and x%10==0:
# #     print("It is divisible by both 5 and 10")
# # else:
# #     print("it is not divisible by 5 and 10")

# # # 12. Find the last digit
# # # Write a program to accept a number and display its last digit.

# # x=int(input("Enter Any Input:"))
# # v=x%10
# # print(v)


# # # 13. Count the number of digits

# # n = int(input("Enter Any Number: "))
# # count = 0

# # while n > 0:
# #     n = n // 10
# #     count = count + 1

# # print("Number of digits:", count)

# # # 14. Reverse a number
# # # Write a program to reverse a given number.

# # # x=int(input("Enter any Input:"))
# # # reverse=x[::-1]
# # # print("Reverse the given number",reverse)
# # # # 15. Check palindrome number
# # # # Write a program to check whether a given number is a palindrome.
# # x=int(input("Enter Any Number:"))
# # orig=x
# # rev=0
# # while  x>0:
# #     s=x%10
# #     reverse=rev*10+s
# #     x=x//10
# # if orig==reverse:
# #     print("Palindrome:")
# # else:
# #     print("Not a Palindrome")



# n = int(input("Enter a number: "))#121
# original = n#121
# rev = 0

# while n > 0:
#     digit = n % 10#121%10--->1
#     rev = rev * 10 + digit#0*10+1--->1
#     n = n // 10#121//10---->12

# if original == rev:#121==121
#     print("Palindrome")
# else:
#     print("Not Palindrome")



# # 16. Find the sum of digits
# # Write a program to calculate the sum of all digits in a given number.
# x=int(input("Enter any Number:"))
# sum=0
# while x>0:
#       digit=x%10
#       total=total + digit
#       x=x//10
# print("The sum of Numbers is:",sum)
      




# # 17. Find factorial
# # Write a program to calculate the factorial of a given number.
# n=int(input("Enter Any Number:"))
# for i in range(n,0,-1):
#     i=i-1
#     print(i=i*i-1)
# 18. Print multiplication table
# Write a program to print the multiplication 
# table of a given number from 1 to 10.

# for i in range(1,11):
#     print(1 ,"X",i,"=",1 * i)

# # 19. Check prime number
# # Write a program to check whether a given number is prime or not.

# x=int(input("Enter any input"))
# if x%2==0:
#     print("It is not a Prime Number")
# else:
#     print("it is a Prime Number")
# # 20. Print numbers from 1 to N
# # Write a program to accept N from the user and print all numbers from 1 to N.

# n=int(input("Enter Any Number:"))
# for i in range(1,n):
#     print(i)

# def replace(a):
# 	b=a[0] +a[1:].replace(a[0],'*')
#     return b


# a=input("Enter Input:")
# b=""
# replace(a)

# def recer(a):
# 	b=''
# 	for i in range(1,len(a)+1):
# 		b= b+ a[-i]
# 	return b
# a=input("Enter Input:")
# recer(a)

# def reverse(a):
#     b = ''
#     for i in range(1, len(a)+1):
#         b = b + a[-i]
#     return b

# a = input("Enter Input: ")
# print(reverse(a))