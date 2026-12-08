# # DAY_HomeWork30_11

# '''
# Write  a  function  to  return  distinct  vowels 
#  of  the  string  without  using  set

# 1) Let  input  be   RaMA  rAo
#     What  is  the  output ?  ---> AO

# 2) Same  as   prog12a  with  minor  changes

# 3) What  does  'hyd' . upper()  do ? ---> Returns  'HYD'
# '''
# def   distinct_vowels(a):
# 	How  to  return  string  with  distinct  vowels
# # End  of  the  function	
# How  to  read  mixed  case  string  
# How  to  call  distinct_vowels()  function
# How  to  print  the  result

def upper(a):
    # a.upper()
    return a.upper()

a=eval(input("Enter Any input"))
result=upper(a)
print("Uppercase:",result)


# # Write  a  function  which  returns  True  if  list  has   
# duplicate  elements  and  False  if  all  the  elements  are  unique
# def  has_duplicates(??):
#     return  True  if  list  has   duplicate 
#  elements  and  False  if  all  the  elements  are  unique
# # End  of  the  function
# How  to  read  list
# How  to  call  has_duplicates()  function
# How  to  print  the  result  i.e. True / False

def  has_duplicates(a):
    b=set(a)
    if len(a)==len(b):
        return False
    return True
a=eval(input("Enput the list:"))
result=has_duplicates(a)
print("result is:",result)



# '''
# # Write  a  program  to  print  tables  1 , 2 , 3 .... n   pagewise

# # 1) What  is  to  be  printed  in  general ?  --->  
# # Table  'i'  where  'i'  varies  from  1  to  n

# # 2) Import   table()  function  defined  in  prog16a   
# # but  do  not  rewrite

# # 3) Do  not  print  all  the  tables  simultaneously
# #     i.e.  print  tables  one  at  a  time
# # '''	
# # How  to  read  value  of  'n'
# # How  to  print  tables  1  to  'n' 
# #   one  at  a  time  but  not  all  simitaneously



# Find outputs  (Home  work)
print( 'green'   in   'Hyd  is  green  city')#True or Hyd is green city 
print('day'   in   'Sankar  dayal  sarma') #Sankar dayal sarma
print('Green'   in   'Hyd  is  green  city')#Error
print('d  is'   in   'Hyd  is  green  city')#Error
print('dis'   in   'Hyd  is  green  city')#Error  
print('iniv'   in   'Srinivas')#Srinivas   
print('iniv'   not   in   'Srinivas')#Error


# '''  (Home  work)
# Slice  demo  program
# 0      1       2        3      4       5       6       7
# R      a      m        a               R       a       o
# -8    -7     -6      -5     -4      -3     -2      -1
# '''
# a = 'Rama Rao'
# print(a [ : 7 : 2])#a[1:7:2]
# print(a [ : 7])# a[1:7:1]
# print(a [2 : 4])#a[2:4:1]
# print(a [2 : ])#a[2:8:1]
# print(a [ : 4 ])#a[1:4]
# print(a [ : : 2])  #  a[0 : 8 : 2]  --->  string  from  indexes  0  to  7  in  steps  of  2  i.e.  Rm<space>a
# print(a [-6 : -1])#a[-6:-1:-1]
# print(a [-6 : ])#a[-6:-1]
# print(a [: -4 : -1])#a[-8:-4:-1]
# print(a [-3 : -1])#
# print(a [-3 : ])#a[-3:-1]
# print(a [ : : ])#a[0:8:2]
# print(a [ : ])#a[0:8]
# print(a [ : : -1])#a[-8:-1:-1]
# print(a [ : : -2])  #  a[-1 : -9 : -2]  --->  string  from  indexes  -1   to  -8  in  steps  of   -2  i.e. oRaa
# print(a [ -2 : : -2])#a[-2:-9:-2]
# print(a [2 : 8])#a[2:8:1]
# print(a [2 : 8 : -1])#Error
# print(a [ : -6 : -1])#
# print(a [2 : -3])#a[2:-3:1]
# print(a [1 : 6 : 2])
# print(a [ : -5 : -5])#
# print(a [2 : -5])#Error
# print(a [2 : -5 : 2])#
# print(a [ : 0 : -1])#Error
# print(a [-5 : 0 : -2])#Error


# '''
# Write  a  function  to  concatenate  two  strings  separated  by  space 
#  but  swap  first  two
# characters  of  the  two  strings.
# Assume  that  each  string  has  a   minimum  of  two  characters

# Let  inputs  be  Java  and  Python
# What  are  the  outputs ?  --->  Pyva<space>Jathon
# '''
# def  concat(???):
# 	How  to  return  the  result  (or)  message
# # End  of  the  function	
# How  read  1st  string
# How  read  2nd  string
# How  to  call  concat()  function
# How  to  print  the  result


# def  concat(a,b):#---->output should be Pyva<space>Jathon
#     #a=Java
#     #b=Python
#     ct_a=b[:2]+a[2:]
#     ct_b=a[:2]+b[2:]
#     return ct_a+" "+ct_b
# a=eval(input("Enter Input:"))
# b=eval(input("Enter Input"))
# result=concat(a,b)
# print("Result:",result)


'''
# Write  a  function  to  return  first  two  and  the  last  two  characters  of  the  string
# Return  an  empty  string  if  string  has  less  than  four  characters

# 1) Let  input  be  PYTHON
#     What  is  the  output ?  ---> PYON

# 2) Let  input  be  Hyd
#     What  is  the  output ?  --->  Nothing
# '''
# def  first_last(???):
# 	How  to  return  first  two  and  last  two  characters  of  the  string  and 
# 	return  an  empty  string  if  string  has  <  4  characters
# # End  of  the  function	
# How  to  read  a  string
# How  to  call  first_last()  function
# How  to  print  the  result


# def  first_last(a):
#     if len(a)>4:
#         new_a=a[:2]+a[-2:]
#         return new_a
#     else:
#         return " "

# a=eval(input("Enter Input"))
# result=first_last(a)
# print("Result:",result)



# '''
# Write  a  program  to  print  all  the  rotations  of  the  string

# Let  input  be  SPACE    
# What  are  the  outputs ?  --->  SPACE
# 										          PACES
# 												  ACESP
# 												  CESPA
# 												  ESPAC
# '''
# def  rotate(???):
# 	How  to  print  all  the  rotations  of  string
# #	End  of  the  function
# How  to  read  a  string
# How  to  call  rotate()  function

# def  rotate(a):
#     for i in range(len(a)):
#         print(a)
#         a=a[1:]+a[0]

# a=eval(input("Enter Input"))
# rotate(a)



# '''
# Write  a  function  to  merge  two  strings  to  form  a  new  string

# 1) Let  inputs  be    HYD   and   VAMSI
#    What  is  the  output  ?  --->  HVYADMSI

#              0     1    2
# a  --->   H     Y    D

#               0    1     2     3    4
# b  --->    V    A    M    S    I


# i       a[i]        b[i]          c
# --------------------------------------------------------
#                                     ''
# 0      'H'         'V'         '' + 'H' + 'V' =  'HV'      									

# 1      'Y'         'A'         'HV' + 'Y' + 'A' =  'HVYA'      									

# 2      'D'         'M'         'HVYA' + 'D' + 'M' =  'HVYADM'      									
# --------------------------------------------------------
# Concatenate  remainging  characters   of  the  other  string  to  object  'c'
# What  is  the  final  result ?  --->  'HVYADMSI'
# '''
# def  merge(????):
# 	How  to  return  merge  of  the  two  strings
# # End  of  the  function		
# How  to  read  1st  string
# How  to  read  2nd  string
# How  to  call  merge()  function
# How  to  print  the  result





# def merge(a, b):
#     c = ''
#     for i in range(min(len(a), len(b))):
#         c = c + a[i] + b[i]
#     if len(a) > len(b):
#         c = c + a[len(b):]
#     else:
#         c = c + b[len(a):]
#     return c
# a = input("Enter first string: ")
# b = input("Enter second string: ")
# result = merge(a, b)
# print("Merged string:", result)



len()  function  demo  program  (Home  work)
print(len('Hyd'))#3 or 2 
print(len('Rama Rao'))#8
print(len('9247'))#error
print(len('+-$'))#error
print(len(''))#0
print(len(' '))#1
print(len('A2#'))#error
print(len(3456))#Error
print('Sec'. len())#3 or 2


# '''
# What  does  len(str)  do  ?  ---> Returns  number  of  characters  in  the  string


# '''


# chr()  function  demo  program
print(chr(65))  #  Converts  unicode  value  65  to  'A'
print(chr(90))#Z
print(chr(97))#a
print(chr(122))#z
print(chr(48))#0
print(chr(57))#9
print(chr(36))#$
print(chr(32))#''



'''
What  does  chr(x)  do ?  ---> Returns  that  character  whose  unicode  value  is  'x'
'''
for i in range(32,123):
    print(chr(i),end=" ")
    print(i,end=" ")


# ord()  function  demo  program
print(ord('A'))  #  Unicode  value  of  'A"  i.e. 65
print(ord('Z'))#90
print(ord('a'))#97
print(ord('z'))#122
print(ord('0'))#48
print(ord('9'))#57
print(ord('$'))#38
print(ord(' '))#32



# '''
# ord()  function
# ------------------
# 1) What  does  ord(ch)  do ?  --->  Returns  unicode  value  of  the  character

# 2) What  are  the  unicode  values  of  'A'  -  'Z' ?  --->  65  to  90
#     What  are  the  unicode  values  of  'a'  -  'z' ?  --->  97  to  122
#     What  are  the  unicode  values  of  '0'  -  '9' ?  ---> 48  to  57

# 3) What  is  another  name  of  unicode ?  ---> Extended  Ascii

# 4) chr()  and  ord()  are  quite  opposite  functions
# '''

'''
Input : A4M3Z5D2

Output :  AEMPZ_DF

 0     1     2     3    4    5    6     7
 A    4     M    3    Z    5    D     2


Iteration        i       a[i]      a[i + 1]         out
--------------------------------------------------------------------------------
                                                             ''
     
	 1               0        'A'         '4'           '' + 'A' + 'E' = 'AE'
     
	 2              2        'M'         '3'           'AE' + 'M' + 'P' = 'AEMP'
	 
	 3              4        'Z'         '5'           'AEMP' + 'Z' + '_' = 'AEMPZ_'
	 
	 4              6        'D'         '2'           'AEMPZ_' + 'D' + 'F' = 'AEMPZ_DF'                                                             
-----------------------------------------------------------------------------------
Hint: Use  chr()  and  ord()  functions
'''
def  next(a):
		How  to  return  the  result  (or)  message
# End  of  the  function		
How  to  read  string
How  to  call  next()  function
How  to  print  the  result


# def next(a):
#     b = ''

#     for i in range(0, len(a), 2):
#         ch = a[i]
#         num = int(a[i + 1])
#         new_char = chr(ord(ch) + num)
#         b = b + ch + new_char
#     return b
# a = input("Enter a string: ")

# result = next(a)

# print("Result:", result)