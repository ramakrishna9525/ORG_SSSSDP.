# # #  (Home  work)
# # # What  are  the  outputs  if  input  is   [25 , 10.8 , 'Hyd' , True]   
# a = input('Enter  list  :  ')# [25 , 10.8 , 'Hyd' , True]  
# print(type(a))#class str
# print(a)# [25 , 10.8 , 'Hyd' , True]  
# b = eval(a) #['25' , 10.8' , 'Hyd' , True' ]
# print(b)# '25' , 10.8' , 'Hyd' , True'
# print(type(b))#class str


# # Find  outputs  (Home  work)
# # a = [10 , 20 , 15 , 18]
# # b = [100 , 200 , 150]
# # print(a + b)# [10 , 20 , 15 , 18,100 , 200 , 150]
# # #print(a + 5)#Error
# # #print(a + '5')#Error
# # #print([10 , 20] + (30 , 40))#Error


# # List  packing
# a = 25
# b = 10.8
# c = 'Hyd'
# d = True
# e = [a , b , c , d]
# print(e)#[25,10.8,'Hyd',True]
# print(type(e))#class list



'''
# Write  a  function  to  return  a  list  of  +ve  values , -ve  values  and  0's  in  a  list

					     
# Input  list --->  [-10 , 20 , 0 , -40 , 0 , 50 , -60]

# Output  list : [2 , 3 , 2]
# '''				        
# def  count(a):
# 	How  to  store  number  of  +ve  elements , -ve  elements  and  zeroes  in   list  
# 	How  to  return  the  list  	
# # End  of  the  function	
# How  to  read  list
# How  to  call  count()  function 
# print('Number  of  +ve  elements : ' , ???)
# print('Number  of  -ve  elements : ' , ???)
# print('Number  of  zeroes : ' , ???)



# Find  outputs
# list = [25 , 10.8 , 'Hyd' ,  True]
# x , *y = list
# print('x : ' , x)#x:25
# print('y : ' , y)#y:[10.8,'Hyd',True]
# *p , q = list
# print('p : ' , p)#p=[25,10.8,'Hyd']
# print('q : ' , q)#q=True



# # Find  outputs  (Home  work)
# list = [25 , 10.8 , 'Hyd' , True]
# #a , b , c , d , e = list#Error
# #a , b , *c , d , e = list#Error
# print('a : ' , a)#error
# print('b : ' , b)#eror
# print('c : ' , c)#error
# print('d : ' , d)#error
# print('e : ' , e)#Error
# a , b , *c , d , e , f = list#Error


# Find  outputs  (Home  work)
# list = [25 , 10.8 , 'Hyd' , True]
# a , b , _  , d = list
# print('a : ' , a)#a:25
# print('b : ' , b)#b:10.8
# print('_ :  ' , _)#_:Hyd
# print('_ : ' , d)#d:True

# Find  outputs (Home  work)
# list = [25 , 10.8 , 'Hyd' , True , 3 + 4j]
# a , b , a , d , a = list
# print('a : ' , a)#a:(3+4j)
# print('b : ' , b)#b:10.8
# print('d : ' , d)#d:True

#  Tricky  program
# Find  outputs (Home  work)
# list = [25 , 10.8 , 'Hyd' , True , 3 + 4j]
# a , b ,  _ , d , _  = list
# print('a : ' , a)#a:25
# print('b : ' , b)#b:10.8
# print('_ : ' , _)#_:3+4j
# print('d : ' , d)#d:True
# print('_: ' , _)#_:3+4j



# Identify  error (Home  work)
# list = [25 , 10.8 , 'Hyd' , True , 3 + 4j]
# a , *b , c , *d , e  = list#Error




# Find  outputs  (Home  work)
# list = [[25 , 10.8] , 'Hyd' , True]
# a , b , c = list
# print('a :  ' , a)#a:[25,10.8]
# print('b :  ' , b)#b:'Hyd'
# print('c :  ' , c)#c:True


# Find  outputs  (Home  work)
# list = [[25 , 10.8] , 'Hyd' , True]
# [a , b] , c , d = list
# print('a : ' , a)#Error
# print('b : ' , b)#Error
# print('c : ' , c)#Error
# print('d : ' , d)#Error
# a , b , c , d = list


# Comparing  Lists
# a = [10 , 20 , 15 , 18]
# b = [10 , 20 , 15 , 18]
# c = [10 , 20 , 25 , 9]
# d = [10 , 20 , 7 , 22]
# print(a == b)#True
# print(a  is   b)#False
# print(a < c)#True
# print(a > d)#True
# print(a >= c)#True
# print(a <= d)#True
# print(a != c)#False
# print(a != b)#False
# print(a == c)#False

# Comparing  Lists  (Home  work)
# a = [10 , 20 , 15 , 18]
# b = [20 , 18 , 15 , 10]
# print(a == b)#False
# print(a  is   b)#False


#  len()  function demo   program  (Home  work)
# a = [ 25, 10.8, 'Hyd', True]
# print(len(a))#4
# b = []
# print(len(b))#0
# c = [[10 , 20] , 30 , 40]
# print(len(c))#3


'''
What  does  len(list)  do ?  ---> Returns  number  of  elements  in  the  list
'''


# sum()  function  demo  program  (Home  work)
# a = [25 , 10.8 , True]
# print(sum(a))#36.8
# b= [3 + 4j , 5 + 6j]
# print(sum(b))#8+10j
# c = [25 , 10.8 , True , 3 + 4j , False]#39.8+4j
# print(sum(c))#Error
# d = [10 , 20 , 15 , 18]
# print(sum(d))#63
#e = [25 , 10.8 , 'Hyd' , True]
#print(sum(e))#error


'''
What  does  sum(list)  do ?  ---> Returns  sum  of  list  elements
'''



#  Find  outputs
# a = [[10 , 20 , 15 , 18]]
# print(sum(a))#63
# print(How  to  determine  sum  of  inner  list  elements)
# print(How  to  determine  sum  of  inner  list  elements  in  another  way)


# max()  and  min()  functions  demo  program  (Home  work)
# a = [10 , 20 , 15 , 18 , 30, 5 , 12]
# print(max(a))#30
# print(min(a))#5
# b = ['Rama' , 'Sita' , 'Rajesh' , 'Kiran' , 'Amar' , 'Vamsi' , 'Manohar']
# print(max(b))# Vamsi
# print(min(b))#Amar
#c = [25 , 10.8 ,  3 + 4j , True]
#print(max(c))#25
#d = [25 , '35']#
#print(max(d))#25
#print(max([]))
#print(min([]))


'''
1) What  does  max(list)  do ?  --->  Returns  largest  element  of  the  list

2) What  does  min(list)  do ?  --->  Returns  smallest  element  of  the  list
'''


# list()  function  demo  program
# a = (10 , 20 , 15, 18)
# b = list(a)#
# print(b)#[10,20,15,18]
# print(type(b))#class list
# print(a  is  b)#False
# print(a == b)#False



#  Find  outputs (Home  work)
# a = range(4 , 10 , 2)
# b = list(a)#[4,6,8]
# print(b)#[4,6,8]
# print(type(b))#class list
# a = list('Vamsi')#['V','a','m','s','i']
# print(a)#Error
# a = list()
# print(a)#[]
# a = {25 , 10.8 , 'Hyd' , True}
#print(list(a)) #error 
#print(list(25))#Error
#print(list(10.8))#Error
#print(list(True))#Error
#print(list(None))#Error





'''
list()  function
-----------------
1) What  does  list(sequence)  do ?  ---> Converts  sequence  to  list  and  returns  list

2) What  does  list(no-args)  do ?  ---> Returns  an  empty  list

3) What  does  list(non-sequence)  do ?  ---> Raises  error


'''



# Find  outputs (Home  work)
# a = ((10 , 20) , (30 , 40 , 50) , (60 , 70 , 80 , 90))
# print(list(a))#[ (10 , 20) , (30 , 40 , 50) , (60 , 70 , 80 , 90)]
# b = { (10 , 20) , (30 , 40 , 50) , (60 , 70 , 80 , 90)}
# print(list(b))#[ (10 , 20) , (30 , 40 , 50) , (60 , 70 , 80 , 90)]#it can any ordered
# c = ([10 , 20] , (30 , 40) , {50 , 60})
# print(list(c))#[ [10 , 20] , (30 , 40) , {50 , 60}]



# # sorted()  function   demo  program
# a = [10 , 20 , 15 , 5 , 12]
# b = sorted(a)#[5,10,12,15,20]
# print(b)#[5,10,12,15,20]
# print(type(b))#class list
# c = sorted(a , reverse = True)
# print(c)#[20,15,12,10,5]
# print(a)#[10 , 20 , 15 , 5 , 12]


'''
sorted()  function
---------------------
1) What  does  sorted(list)  do  ?  --->  Sorts  elements  of  the  list  in  ascending  order

2) Where  are  the  results  stored  ?  ---> In  another  list

3) Is  argument  list  modified ?  ---> No  and  it  remains  unchanged

4) How  to  sort  list  in  descending  order ?  --->  sorted(list , reverse = True)
'''

# Find  outputs  (Home  work)
# a = ['Rama',  'Rajesh',  'Amar',  'Sita',  'Vamsi'  ,  'Kiran'  , 'Rama  Rao']
# b = sorted(a)#['Amar','Kiran','Rajesh,'Rama','Rama Rao','Sita','Vamsi']
# print(b)#['Amar','Kiran','Rajesh,'Rama','Rama Rao','Sita','Vamsi']
# c = sorted(a , reverse = True)
# print(c)#['Vamsi','Sita','Rama Rao','Rama','Rajesh','Kiran','Amar']
# print(a)#['Rama',  'Rajesh',  'Amar',  'Sita',  'Vamsi'  ,  'Kiran'  , 'Rama  Rao']



# Find  outputs  (Home  work)
# a = [25, 10.8, 'Hyd', True] 
# #print(sorted(a))  #error
# a = [25 , 10.8 , True]
# print(sorted(a))#[True,10.8,25]


# all()  function demo  program 
# a = [12 > 10 , 5 < 20 , 30 == 30]
# print(all(a))#true
# b = [9 >= 6 , 12 <= 9 , 6 == 6]
# print(all(b))#False
# c = [25 , 10.8 , '' , True , 3+4j , 'Hyd']
# print(all(c))#False
# d = [10 , 0 , 20]
# print(all(d))#False
# e = []
# print(all(e))#True


'''
all()  function
-----------------
1) What  does  all(list)  do ?  ---> 
 Returns  True  when  every  element of  the  list  is  True  and  False  otherwise

2) When  does  it  return  False ?  ---> 
 When  at  least  one  element  of  the  list  is  False

3) if  cond1  and  cond2  and  cond3  and  cond4:
    How  to  reduce  the  four  conditions  to  a  single  condition ?  ---> 
      list  = [cond1 , cond2 , cond3 , cond3
																											   if  all(list)
'''

# any()  function demo program  (Home  work)
# a  = [12 > 18 , 5 < 20 , 35 == 30]
# print(any(a))#True
# b = [12 > 18 , 25 < 20 , 35 == 30]
# print(any(b))#False
# c = [0 , 0.0 , '' , 25 , 0 + 0j , False]
# print(any(c))#True
# d = [0 , 0.0 , '' , 0 + 0j , False]
# print(any(d))#False
# e = []
# print(any(e))#False


'''
any()   function
-------------------
1) What  does  any(list)  do ?  --->
 Returns  True  when  at  least  one  element  of  the  list  is  True  and  False  otherwise

2) When  does  it  return  False ?  ---> 
 When  every  element  of  the  list  is  false

3) if  cond1  or  cond2  or  cond3  or  cond4:
    How  to  reduce  the  four  conditions  to  a  single  condition ?  ---> 
      list = [cond1 , cond2 , cond3 , cond4]
																											    if  any(list):

4) all()  and  any()  functions  are  used  as  an  alternative 
 when  there  are  too  many  conditions  in  if  and  while
'''

# del  operator  demo  program (Home  work)
# a = [10 , 20 , 15 , 18]
# print(a)#[10 , 20 , 15 , 18]
# del    a[2]#[10 , 20 , 18]
# print(a)#[10 , 20 , 18]
# del  a[3]#error
# #del  a
# #print(a)#error


# append()  method  demo  program (Home  work)
# list = [10 , 20 , 15 , 18]
# print(list)#[10 , 20 , 15 , 18]
# list . append(19)#[10 , 20 , 15 , 18,19]
# print(list)#[10 , 20 , 15 , 18,19]




#  Find  outputs (Home  work)
# list = []
# print(list)#[]
# list . append(25)#[25]
# list . append(10.8)#[25,10.8]
# list . append('Hyd')#[25,10.8,'Hyd']
# list . append(True)#[25,10.8,'Hyd',True]
# print(list)##[25,10.8,'Hyd',True]


# Find  outputs  (Home  work)
# list = []
# for  x  in   range(0 , 50 , 10):
# 	list . append(x)
# print(list)#[0,10,20,30,40]


#  Find  outputs  (Home  work)
# a = [10 , 20 , 30]
# a . append('Hyd')
# print(a)#[10 , 20 , 30,'Hyd']
# print(len(a))#4
# print(How  to  print  4th  element  of  list  'a')#print(a[4])
# print(How  to  print  'H')#print(a[4,0])
# print(How  to  print  'y')#print(a[4,1])
# print(How  to  print  'd')#print(a[4,2])


'''
Write  a  function  to  print  number  of  500's , 200's , 100's , 50's , 20's , 10's , 5's ,  2's ,  1's   in  a  number

Let  input  be  2628
What  are  the  results ?  --->  500 - 5
											     100 - 1
											     20 - 1
											     5 - 1
											     2 - 1
											     1 - 1
		                       
1) Output  List --->   [5 , 0  , 1 , 0 ]
		              	     
2) Let  input  be  2628
    What  is  the  result  of  2628 // 500 ?  --->  5
    What  is  the  result  of  2628 % 500  ?  ---> 128
    What  is  the  result  of  128 // 200 ?  --->  0
    What  is  the  result  of  128 % 200 ?  ---> 128	
    What  is  the  result  of  128 // 100 ?  --->  1	
    What  is  the  result  of  128 % 100 ?  ---> 28	
    What  is  the  result  of  28 // 50 ?  ---> 0	
    What  is  the  result  of  28 % 50 ?  ---> 28	
    and  so  on
'''

# def denomination(n):
#     a = []
#     notes = [500, 200, 100, 50, 20, 10, 5, 2, 1]
#     for i in notes:
#         count = n // i
#         a.append(count)
#         n = n % i
#     return a
# n = int(input('Enter amount: '))
# result = denomination(n)
# print('Number of notes:', result)



# def  denom(n):
# 	How  to  create  an  empty  list  'b' 
# 	How  to  store  results  in  list  'b'
# 	How  to  return  list  'b'
# # End  of  the  function
# a = [500 , 200 , 100 , 50 , 20 , 10 , 5 , 2 , 1] 
# How  to  read  a  number
# How  to  call  denom()  function
# How  to   print  lists  'a'  and  'b'


# def merge(a, b):
#     c = []
#     i = 0
#     j = 0

#     while i < len(a) and j < len(b):
#         if a[i] < b[j]:
#             c.append(a[i])
#             i += 1
#         else:
#             c.append(b[j])
#             j += 1

#     while i < len(a):
#         c.append(a[i])
#         i += 1

'''
Write  a  function  to  merge  two  sorted  lists  to  produce  another  sorted  list

1) Assume  that  each  list  is  sorted

2) Do  not  use  sort()  method  (or)  sorted()  function

3)                          0     1     2      3     4
     List  'a'   --->  [10 , 20 , 30 ,  40 , 50]
     
	 List  'b'   --->  [5 , 12 , 20 , 37]
	                         0    1     2     3
	 List  'c' --->  [5 , 10 , 12 , 20 , 20 , 30 , 37 , 40 , 50]
'''
# def  merge(a , b):
# 	How  to  return  merge  of  two  sorted  lists  'a'  and  'b'
# # End  of  the  function
# How  to  read  1st  list
# How  to  read  2nd  list
# How  to  call  merge()  function
# How  to  print  the  result


# def del_element(a, x):
#     b = []
#     for i in range(len(a)):
#         if a[i] != x:
#             b.append(a[i])
#     return b
# a = eval(input('Enter a list: '))



#  Find  outputs (Home  work)
# a = [10 , 20 , 30 , 40]
# b = [50 , 60 , 70]
# a . insert(2 , b)
# print(a)#[10 , 20 , [50 , 60 , 70], 30 , 40]
# print(len(a))#5
# print(How  to  print  inner  list)#print(a[2,0])
# print(How  to  print  50)#print(a[3,0])
# print(How  to  print  60)#print(a[3,1])
# print(How  to  print  70)#print(a[3,2])


# remove()  method  demo  program  (Home  work)
# try:
# 	list = [10 , 20 , 15 , 18 , 15 , 12 , 15 , 19]
# 	list . remove(15)
# 	print(list)/#[10 , 20 ,  18 , 12  , 19]
# 	list . remove(25)
# except:
# 	print('25  is   not  in  the  list')
# #25  is   not  in  the  list

'''
remove()   method
---------------------
1) What  does  remove(x)  do ?  ---> 
Removes   first  occurance  of  'x'  from  the  list

2) What  does  remove()  method  do  if  'x'  is  not   in  the  list ?  --->  
Raises  ValueError

3) How  to  remove  all  ocurances  of  'x'  from  the  list ?  --->  
Call  remove()  method  in  a  loop
'''

'''
Write  a  function  to  delete  'all'  occurences  of  'x'  from  the  list

Let  1st  input  be   [10 , 20 , 15 , 18 , 19 , 15 , 17 , 20 , 15 , 14]  and
2nd  input  be  15
What  is  the  output ?  ---> [10 , 20 ,  18 , 19 , 17 , 20 , 14]
'''
# def  del_element(???):
# 	How  to  remove  all  occurances  of  'x'  from  list  'a'
# # End  of  the  function	
# How  to  read  the  list
# while  True:
# 	How  to  read  element  to  be  deleted
# 	How  to  call  del_element()  function
# 	How  to  print  list  after  deletion
# 	ch = input('Would  you  like  to  delete  another  element  (y / n) ?  :  ')
# 	if  ch  in  'Nn':
# 		break
# # End  of  while  loop
# print('Good  Bye')

# def del_element(a, x):
#     b = []
#     for i in range(len(a)):
#         if a[i] != x:
#             b.append(a[i])
#     return b
# a = eval(input('Enter a list: '))
# while True:
#     x = int(input('Enter element to be deleted: '))
#     a = del_element(a, x)
#     print('List after deletion:', a)

'''
Write  a  function  to  sort a  list  without  using  sorted()  function  and  sort()  method

Let  input  be  [10 , 20 , 15 , 18 , 5]

What  is  the  output ?  ---> []


Iteration   Smallest  element     new  list                               Input  List
---------------------------------------------------------------------------------------------
                                                       []                                    [10 , 20 , 15 , 18 , 5]
      
	  1                  5                           [5]                                   [10 , 20 , 15 , 18]

	  2                10                          [5 , 10]                             [20 , 15 , 18]
	  
	  3                15                          [5 , 10 , 15]                       [20 , 18]
	  
	  4                18                          [5 , 10 , 15 , 18]                 [20]
	  
	  5               20                          [5 , 10 , 15 , 18 , 20]          []
	  
How  long  is  the  procedure  repeated ?  ---> Until  input  list  is  empty
'''
# def  sort(a):
# 	How  to  create  an  empty  list  'b'
# 	How  to  store  results  in  list  'b'
# 	How  to  return  list  'b'	
# # End  of  the  function	
# How  to  read  the  list
# How  to  call  sort()  function
# How  to  print  the  result



# '''
# Write  a  function  to  return  n-th  largest  element   of   a   list

# Let  list  be  [10 , 20 , 30 , 25 , 40 , 35 , 12 , 5]

# Let  'n'  be  3  (3rd  largest)

# What  is  the  output ?  --->  30


# Iteration       Largest  element      Input  list
# -----------------------------------------------------
#        1                40                 [10 , 20 , 30 , 25 , 35 , 12 , 5]
       
# 	   2                35                 [10 , 20 , 30 , 25 , 12 , 5]
	   
# 	   3                30                 [10 , 20 , 25 , 12 , 5]
# '''
# def  nth_largest(a , n):
# 	How  to  return  nth  largest  element  of  list  and  return  message  if  nth  largest  element  does  not  exist
# # End  of  the  function		
# How  to  read  the  list
# while  True:
# 	How  to  read  value  of  'n'
# 	How  to  print  nth  largest  element  of  list
# 	ch = input('Do  you  need  another  largest  element  (y / n) ?  :  ')
# 	if  ch  in  'Nn':
# 		break
	

# def nth_largest(a, n):
#     if n <= 0 or n > len(a):
#         return 'Nth largest element does not exist'
#     for i in range(n):
#         large = max(a)
#         if i == n - 1:
#             return large
#         a.remove(large)
# # Read the list
# a = eval(input('Enter a list: '))


#  pop()  method  demo  program
# a = [10 , 20 , 15 , 18 , 12]
# print(a . pop(2))#15
# print(a)#[10 , 20  , 18 , 12]
# #print(a . pop(len(a)))#Error
# print(a . pop(-3))#     20  [10,18,12]
# print(a)#20
# #print(a . pop(-4))#Error
# print(a . pop())#[12]
# print(a)#[10,18]
# #b = []
# #b . pop()#()



'''
pop()   method
------------------
1) What  does  pop(index)  do ?  ---> 
Removes  element  at  the  specified  index
																			and 
														 returns  the  deleted   element

2) What  does  pop(invalid-index)  do  ?  ---> 
Raises  IndexError

3) What  does  pop(No-args)  do ?  --->  Removes  last  element  of  the  list 		and 
												 returns  the  deleted  element

4) How  many  arguments  can  pop()  method  have ?  ---> 1  (or)  0

5) What  does  pop(No-args)  do  when  list  is  empty ?  ---> Raises  error

6) del  list[index]
    list . pop(index)
    What  is  the  difference ?  --->
      del  operator  removes  element  but  does  not  return  the  deleted  element
   whereas  pop()  method  not  only  deletes  element  but  also 
   returns  the  deleted  element
'''


# clear() method  demo program  (Home  work)
# list = [10 , 20 , 15 , 18]
# print(list)#[10 , 20 , 15 , 18]
# list . clear()#[]
# print(list)#[]


'''
clear()  method
------------------
1) What  does  clear()  method  do ?  --->
 Removes  all  the  elements  of  the  list  and  list  becomes  empty

2) What  about  remove()  and  pop()  methods  ?  --->  
They  remove  single  element  of  the  list
'''

# reverse()  method  demo  program (Home  work)
# a = [10 , 20 , 15 , 18]
# print(a)#[10 , 20 , 15 , 18]
# a . reverse()
# print(a)#[18,15,20,10]


'''
reverse()  method
---------------------
1) What  does  reverse()  method  do ?  --->
 Reverses  all  the  elements  of  list

2) Where  are  the  results  stored ?  ---> 
 In  the  same  list  replacing  existing  elements (List  is  mutable)
'''


#  sort()  method  demo  program (Home  work)
# list = [10 , 20 , 15 , 18 , 5]
# print(list)# [10 , 20 , 15 , 18 , 5]
# list . sort()#[5,10,15,18,20]
# print(list)#[5,10,15,18,20]
# list . sort(reverse = True)
# print(list)#[20,18,15,10,5]



# Find  outputs (Home  work)
# a = ['Rama' , 'Rajesh' , 'Amar' ,  'Sita' ,  'Vamsi' , 'Kiran' , 'Rama  Rao']
# print(a)#['Rama' , 'Rajesh' , 'Amar' ,  'Sita' ,  'Vamsi' , 'Kiran' , 'Rama  Rao']
# a . sort()#['Amar',Kiran,'Rajesh','Rama','Rama Rao','Vamsi']
# print(a)#['Amar',Kiran,'Rajesh','Rama','Rama Rao','Vamsi']
# a . sort(reverse = True)#['Vamsi','Rama Rao','Rama','Rajesh','Kiran','Amar']
# print(a)#['Vamsi','Rama Rao','Rama','Rajesh','Kiran','Amar']

# Identify  error (Home  work)
# a = [25 , 10.8 ,  'Hyd' ,  True]
# a . sort()#error



# count()  method  demo    program (Home  work)
a = [10 , 20 , 15 , 18 , 15 , 12 , 14 , 15 , 19]
print(a . count(15)) #3
print(a . count(25)) #Error
print(len(a)) #9


'''
What  does  list . count(x)  do ?  --->
 Returns  number  of  times  'x'  is  in  the  list
'''


'''
# Tricky  program
# Write  a  function  to  remove  all  duplicate  elements  of  the  list  (Not  even  single  occurance) 
# Let  input  be  [17 , 10 , 20 , 10 , 15 , 19 , 10 , 14 , 12 , 10 , 18 , 15 , 19 , 12 , 19]
# What  is  the  output ?  ---> [17 , 20 , 14 , 18]

# 1) b = []

# 2) How  many  17's  are  in  the  list ?  --->   1
#     How  many  10's  are  in  the  list ?  --->  4
#     How  many  20's  are  in  the  list ?  --->  1
#     How  many  15's  are  in  the  list ?  --->  2
#     How  many  19's  are  in  the  list ?  --->   3
#     How  many  14's  are  in  the  list ?  --->  1
#     How  many  12's  are  in  the  list ?  --->  2
#     How  many  18's  are  in  the  list ?  --->  1
# '''

# def remove_dup_element(a):
#     b = []
#     for i in range(len(a)):
#         if a.count(a[i]) == 1:
#             b.append(a[i])
#     return b
# a = eval(input('Enter List: '))

# result = remove_dup_element(a)

# print('List without duplicate elements:', result)

# def  remove_dup_element(a):
# 	How  to  create  an  empty  list  'b'
# 	How  to  store  results  in  list  'b'
# 	How  to  return  list  'b'
# # End  of  the  function
# a = eval(input('Enter  List :  '))
# How  to  call  remove_dup_element()  function
# print('List  without  duplicate  elements (Not  even  single  occurance :  ' ,  ???)






'''
# Write  a  function  to  determine  all  the  list  elements  are  identical  or  not

# 1) Let  input  be  [25 , 25 , 25 , 25]
#     What  is  the  output ?  ---> All  the  elements  are  identical
#     How  many  elements  are  in  the  list ?  ---> 4
#     How  many  times  is  first  element  repeated ?  ---> 4

# 2) Let  input  be  [10 , 10 , 20 ,  10]
#     What  is  the  output ?  ---> All  the  elements  are  not  identical
#     How  many  elements  are  in  the  list ?  ---> 4
#     How  many  times  is  first  element  repeated ? ---> 3
# '''
# def  identical(a):
# 	return  message  identical  (or)  not  identical  
# #  End  of  the  function		
# How  to  read  a  list
# How  to  call  identical()  function
# How  to  print  the  result


# def identical(a):
#     if a.count(a[0]) == len(a):
#         return 'All the elements are identical'
#     else:
#         return 'All the elements are not identical'
# a = eval(input('Enter a list: '))

# result = identical(a)

# print(result)


'''
# Write  a  function  for  duplicate  largest.

# Function  should  return  a  list  containing  indexes  of  each  largest  element

# Also  print  number  of  times  largest  element  is  repeated

# Assume  that  largest  element  is  present  at  multiple  locations  of  list

# Input  List :  [10 , 20 , 30 , 25 , 18 , 30 , 19 , 18 , 30 , 25]
# 			           0     1     2     3    4     5     6    7     8     9

# What  is  the  output  list ?  --->  [2 , 5 , 8]
# Number  of  times  largest  element  is  repeated : 3
# '''
# def  duplar(a):
# 	How  to  create  an  empty  list  'b'
# 	How  to  store  results  in  list  'b'
# 	How  to  return  list  'b'
# # End  of  the	 function
# a = eval(input('Enter  list  with  duplicate  largest  elements :  '))
# How  to  call  duplar()  function
# How  to  print  list  of  indexes  of  largest  element  
# How  to  print  number  of  times  largest  element  is  found

# def duplar(a):
#     b = []
#     large = max(a)
#     for i in range(len(a)):
#         if a[i] == large:
#             b.append(i)
#     return b
# a = eval(input('Enter list with duplicate largest elements: '))
# result = duplar(a)
# print('Indexes of largest element:', result)
# print('Number of times largest element is repeated:', len(result))


    '''
Write   a  program  to  count  number  of   characters , words ,  spaces , tabs , sentences , vowels  and  consonants  in  a   string

Input :  Rama Rao

List  'a'  --->   [8               2             1            0             0                4                 3]
                       Chars     Words   Spaces     Tabs     sentences    Vowels     Consonants
'''
# def  count_all(str):	
# 	How  to  create  an  empty list  'a'
# 	How  to  store  7  results  in  list  'a'
# 	How  to  return  list	 'a'
# #  End  of   function
# b = ['Chars' , 'Words' , 'Spaces' , 'Tabs' , 'Sentences' , 'Vowels' , 'Consonants']
# str = input('Enter  a  string :  ')
# How  to  call  cout_all()  function
# How  to  print  lists  'b'  and   'a'


def count_all(s):
    a = []

    chars = len(s)
    words = len(s.split())
    spaces = s.count(' ')
    tabs = s.count('\t')
    sentences = 0
    vowels = 0
    consonants = 0

    for ch in s:
        if ch in '.?!':
            sentences += 1

        if ch.isalpha():
            if ch.lower() in 'aeiou':
                  





# index()  method  demo  program  (Home  work)
a = [10 , 20 , 15 , 12 , 14 , 15 , 18 , 19 , 15 , 12 , 25]
#     0     1     2    3    4     5    6    7     8    9    10
try:
	i = a . index(15)
	while  True:
		print(i)
		i = a . index(15 , i + 1)
except:
	print(F'15  is  found  {a . count(15)}  times ')


'''
index()  method
-------------------
1) What  does  index(x)  do ?  --->  Returns  index  of  'x'  in  the  list

2) What  does  index(invalid-element)  do  ?  ---> Raises  an  error  but  does  not  return  -1

3) list . index(x , i)
    list . index(x)
    What  is  the  difference  ?  --->	
      list . index(x , i)  searches  for  'x'  from  index  'i'  of  the  list  but
			 list . index(x)   searches  for  for  'x'  from  index  0  of  the  list


Note:
1) What  are  the  four  search  methods  in  str  class  --->
 find() , rfind() , index() , rindex()

2) What  is  the  only  search  method  in  list  class  ---> index()
'''


# copy()  method  demo program  (Home  work)
a = [10 , 20 , 15 , 18]
b = a . copy()#[10 , 20 , 15 , 18]
print(b)#[10 , 20 , 15 , 18]
print(a  is  b)#[10 , 20 , 15 , 18]
print(a  ==  b)#true
c = a[:]#
print(c)
print(a  is  c)
print(a  ==  c)
d = a
print(d)
print(a  is  d)
print(a  ==  d)


'''
copy()  method
------------------
1) What  does  copy()  method  do ? ---> Returns  a  new  list  with  same  elements 

2) b = a . copy()
    What  is  another  way  to  copy  list  elements  to  another list ?  ---> b = a[:]
'''




#  Find  outputs (Home  work)
a = [10, 20, 15, 18]
b = a  
print(a  is  b) #False
print(a  ==  b) #True
b[2] = 12 # [10, 20,12, 15, 18]
print(a)#[10, 20,12, 15, 18]