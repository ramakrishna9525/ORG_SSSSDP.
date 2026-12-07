# #  Write  a  program  to  print  tables  like  a  slide  show
# How  to  read  number  of  tables
# How  to  print  tables  1  to  'n'   with  a  time  gap  of  5  seconds


'''
Modify  following  program  with  walrus  operator

Hint:  Combine  lines  7 , 8  and  10  to  a  single  line  with  walrus  operator
'''
# a = 'Hyd is green city. Hyd is hitec city. Hyd is his cityi'
# index = a . find('is')
# while  index != -1:
# 	print(index)
# 	index = a . find('is' , index + 1)
# print('End')



# Modify  the  following  program  with  index()  method
a = 'Hyd is green city. Hyd is hitec city. Hyd is his cityi'
index = a . find('is')
while  index != -1:#4   #19   #35   38
	print(index)#4  #19   #35  #38
	index = a . find('is' , index + 1)#4+1-->5   #19---->20    #35---> 36 --->38
print('End')#End







'''
index()  method
-------------------
It  is  same  as  find()  method  except  that  it  
raises   error (but  not  -1) when  string  is  not  found

Syntax :  Same  as   find()  method
'''



# Modify  following  program  with  rfind()  method
a = 'Hyd is green city. Hyd is hitec city. Hyd is his city'
index = a . find('is')
while  index != -1:# -5
	print(index)#-5
	index = a . find('is' , index + 1)-
print('End')



# rfind()  method
# -------------------
# 1) What  does  str1 . rfind(str2 , x , y)  
# do ?  --->  Returns  index  of  str2  in  str1   between  indexes  y - 1  downto  x
# 																			  i.e. right  to  left

# 2) What  does  str1 . rfind(str2)  do ?  --->  Returns  
# index  of  str2  in  str1   between  indexes  len(str1) - 1  downto  0
# 																     i.e. right  to  left

# 3) What  does  str1 . rfind(str2 , x)  do ?  ---> 
#  Returns  last  occurance  of  str2  in  str1  irrespective  of  index  'x'

# 4) How  many  arguments  can  rfind()  method  have ?  --->  1  , 2  (or)  3

# 5) What  does  rfind()  method  return  (+ve  (or)  -ve  index) ?  --->  +ve  index  even  though  search  is  from  right  to  left

# 7) What  does  rfind()  method  do  if  str2  is  not  in  str1 ?  ---> Returns  -1



# Modify  following  program  with  rindex()  method
a = 'Hyd is green city. Hyd is hitec city. Hyd is his city'
index = a . find('is')
while  index != -1:
	print(index)
	index = a . find('is' , index + 1)
print('End')


# rindex()  method
# --------------------
# It  is  same  as   rfind()  method  except
#   that  it  raises  error  but  not  -1  when  string  is  not  found


#  count()  method  demo  program (Home  work)
a = 'Hyd is green city. Hyd is hitec city. Hyd is his city'
print(a . count('is'))#4
print(a . count('is' , 19 , 48))#
print(a . count('was'))#Error
print(a . count('is' , 25)) #


'''
count()
---------
1) What  does  str1 . count(str2)  do ? --->  
Returns  number  of  times  str2  is  found  in  str1

2) What  does  str1 . count(str2 , x)  do ? ---> 
	Returns  number  of  times  str2  is  in  str1  between  indexes  x  and  len(str1) - 1														

3) What  does  str1 . count(str2 , x , y)  do ? --->														
Returns  number  of  times  str2  is  found  in  str1  between  indexes  x  and  y - 1													
'''



#  Find  outputs  (Home  work)
a = 'Hyd is\tgreen\ncity.Hyd is\thitec\ncity.Hyd is\this\ncity'
print(a . count(' '))#3
print(a . count('\t'))#3
print(a . count('\n'))#3




'''
Write  a   function  to  return  the  char  which  is  repeated  max  number  of   times

Input  :  RAMA RAO
Convert  input  to  set :   {'R' , 'A' , 'M' , ' ' , 'O'}

How  many  R's  are  in  the  string ?  --->  2

How  many  A's  are  in  the  string ?  ---> 3

How  many  M's  are  in  the  string ?  ---> 1

How  many  spaces  are  in  the  string ?  --->  1

How  many  O's  are  in  the  string ?  --->  1

ctr = 3

mode =  'A'

What  is  the   result ?  ---> 'A'
'''
# def  mode(a):
# 	How  to  return  the  first  char  which  is  repeated  max  number  of  times
# # End  of  the  function
# How  to  read  string
# How  to  call  mode()  function
# How  to  print  the  result

def mode(a):
    if not a:
        return None  # Handle empty string

    counts = {}
    for ch in a:
        counts[ch] = counts.get(ch, 0) + 1

    max_char = a[0]
    max_count = 0

    for ch, count in counts.items():
        if count > max_count:
            max_count = count
            max_char = ch

    return max_char

# Read string
s = input("Enter any string: ")

# Call mode() function
result = mode(s)

# Print the result
print("First character repeated max number of times:", result)



#  replace()  method  demo  program
a = 'Hyd  is  green  city.  Hyd  is  hitec  city.  Hyd  is  his  city'
b = a . replace('is' , 'was')
print(b)#Hyd  was  green  city.  Hyd  was  hitec  city.  Hyd  was  hwas  city
print(a)#Hyd  is  green  city.  Hyd  is  hitec  city.  Hyd  is  his  city


'''
replace()  method
---------------------
1) What  does  replace(x , y)  do ?  --->  
Returns  a  string  where  every  occurance  of  'x'  is  replaced  with  'y'

2) a . replace(x , y)
    Is  object  'a'  modified ?  ---> 
	  No   becoz  str  object  is  immutable

3) a = a . replace(x , y)
    Is  it  valid ?  --->  Yes  and  it  modifies  reference  but  not  object
     					   	      i.e.  Ref  'a'  points  to  the  new  string
'''



# Write  a  program  to  replace  every  occurance  of  
# first  character  in  the  string  with  '*'  except  first  character

# Let  input  be  'babble'
# What  is  the  output ?  ---> ba**le

def replace(a):
	b=a[0] +a[1:].replace(a[0],'*')
    return b
a=input("Enter Input:")
b=""
replace(a)

# def  replace(???):
# 		How  to  return  the  result
# #  End  of  the  function		
# How  to  read  a  string
# How  to  call  replace()  function
 How  to  print  the  result




# Find  outputs (Home  work)
# a = '15:36:48'
# print(a . split(':'))
# print(a)#[15 26 28]


# Find  outputs  (Home  work)
a = 'Hyd\nis green\tcity'
print(a . split(' '))#[Hyd is green city]
print(a . split())#[Hyd is green city]
print(a . split('green'))#[Hyd is city]
print(a . split(''))#Error


# Find  outputs  (Home  work)
a = 'Hyd	is	green	city' #  There  is  tab  between  the  words
print(a . split('\t'))#[Hydisgreencity]
print(a . split())#[Hyd is green city]
print(a . split(' '))# [ 'Hyd' 'is' 'green' 'city']


# Find  outputs (Home  work)
a = 'Hyd   is   green   city'  #  There  are  3  spaces  between  the  words
print(a . split())#['Hyd' 'is' 'green' 'city']
print(a . split(' '))#['Hyd'  'is'  'green'  'city']


# Find  outputs  (Home  work)
a = 'www.gmail.com'
print(a . split('.'))#['www' 'gmail' 'com']




# Write  a  program  to  evaluate  an  expression  which  contains  only  +  symbols
# Let  input  be  23 + 456 + 7 + 8912

# Print  the  sum

# Hint:  Use  split()  method
# '''
# def  evaluate(a):
# 	How  to  return  the  result  (or)   message
# # End  of  the  function	
# How  to  read  the  expression
# How  to  evaluate()  function
# How  to  print  the  result


'''
Write  a  function  to  convert  time  string  into  seconds

# 1) Let  input  be  15 : 38 : 46
#    What  is  the  output ? ---> 15 * 3600 + 38 * 60 + 46

# 2) What  is  the  range  of  hours ?  ---> 0  to  23
#     What  is  the  range  of  minutes ? ---> 0  to  59
#     What  is  the  range  of  seconds ?  ---> 0  to  59
# '''
# def  eval(a):    	
# 	How  to  convert  hh : mi : ss  to  seconds
# # eval('15:48:60')
# How  to  read  time  string
# How  to  call  eval()  function
# How  to  print  the  result


#  join()   method  demo  program
a = ['15' , 'Aug' , '1947']
print('-' . join(a))  #   15-Aug-1947
print('' . join(a))   # '15' 'Aug' '1947' 
print(' ' . join(a)) #' 15 ' ' Aug ' ' 1947 ' 
print(a . join(':'))  #  Error
print(join(a))#Error  


'''
join()  method
-----------------
1) What  does  join()  method  do ?  
--->  Joins  a  sequence  of  strings  with  the  delimeter  to  form  a  new  string

2) What  is  the  argument  of  join()  method ?  ---> Sequence  of  strings

3) What  does  join()  method  return ?  ---> The  joined  String

*4) In  other  words,  join()  method  converts  sequence  of  strings  to  a  string

5) Finally  join()  method  converts  list / tuple / set  to  a   string

6) a = (15 , 'Aug' , 1947)
    Is  '/' . join(a)  valid ?  --->  No  becoz  tuple  does  not  have  strings

7) What  is  the  difference  between  split()  and  join()  methods ?  --->														
split()  method  converts  string  to  a   list  of  strings but
join()  method  converts  a  sequence  of  strings  to  a  string

8) In  other  words,  split()  and  join()  are  quite  opposite  methods


Note:
1) 'Hyd' . method()
    Where  is  the  method  searched  and  why ?  
	---> In  str  class  becoz  method  is  called  wrt  string

2) [10 , 20 , 30] . method()
    Where  is  the  method  searched  and  why ?  
	---> In  list  class  becoz  method  is  called  wrt  list
	
3) (10 , 20 , 30) . method()
    Where  is  the  method  searched  and  why ?  
	--->  In  tuple  class  becoz  method  is  called  wrt  tuple
	
4) {10 , 20 , 30} . method()
    Where  is  the  method  searched  and  why ?  
	--->  In  set  class  becoz  method  is  called  wrt  set
	
5) {10 : 20 , 30 : 40} . method()
    Where  is  the  method  searched  and  why ?  
	--->  In  dict  class  becoz  method  is  called  wrt  dictionary
	
6) function()
    Where  is  the  function  searched  and  why ? 
	  --->  In  current  module  and  in  builtins  
	  becoz  it  is  not  called  wrt
   any  object	
'''


#  Find  outputs  (Home  work)
a = ['15' , '36' , '48']
print(':' . join(a))#()'15:36:48')
b = ('Hyd' , 'is' , 'green' , 'city')
print(' ' . join(b))#'Hyd is green city'
c = {'10' , '20' , '15' , '25' , '52'}
print(',' . join(c))#10,20,15,25,52
d = ['www' , 'gmail', 'com']
print('.' . join(d))#www.gmail.com
e = [15 , 36 , 48]
print(':' . join(e))#15:36:48
f = ['Sankar' , 'Dayal' , 'Sarma']
print('' . join(f))#'Sankar' 'Dayal' 'Sarma'
g = range(5)
print('-' . join(g))#1-2-3-4


# startswith()  method  demo  program  (Home  work)
a = 'Hyderabad is green city'
print(a . startswith('Hyd'))#True  
print(a . startswith('Sec'))#False  
print(a . startswith('hyd'))#False
print(a . startswith('green' , 13))#True  
print(a . startswith('is' , 10 , 20)) #Error or False


'''
startswith()  method
-------------------------
1) str1 . startswith(str2) 
   What  does  it  do ?  ---> 
	 Returns  True  when  str1  starts  
	 with  str2  and  False  otherwise

2) str1 . startswith(str2 , x) 
    What  does  it  do ?  ---> 
	Returns  True  when  str1  starts  
	with  str2  from  index  'x'  and  False  otherwise

3) str1 . startswith(str2 ,  x , y) 
    What  does  it  do ?  ---> 
Returns  True  when  str1  starts  with  str2 
 between  indexes  x  and  y - 1  and  False  otherwise
'''


# endswith()  method  demo  progrram (Home  work)
a = 'Hyd is green city'
print(a . endswith('city'))#True  
print(a . endswith('town'))#False
print(a . endswith('green' , 3 , 12))##False  
print(a . endswith('green' , 3 , 13))  #True
print(a . endswith(' ' , 3 , 13))#  True
print(a . endswith('city' , 13)) #False


'''
endswith()  method
-------------------------
1) str1 . endswith(str2) 
   What  does  it  do ?  
   --->  Returns  True  when  str1  ends  with  str2  and  False  otherwise

2) str1 . endtswith(str2 , x , y) 
    What  does  it  do ? 
 ---> Returns  True  when  str1  ends  with 
   str2  between  indexes  x  and  y - 1  and  False  otherwise
	
3) str1 . endtswith(str2 , x) 
    What  does  it  do ?  --->  
	Returns  True  when  str1  ends  with 
	  str2  between  indexes  x  and  len(str1) - 1  and  False  otherwise	
'''



Write  a  program  to  append  'ing'  to  input  string.
Append  'ly'  to  the  string  if  the  string  already  ends  with  'ing'.
Leave  the  string  unchanged  if  string  has  lessthan  three  characters

1) What  is  the  output  if  input  is  'interest' ?  ---> interesting

2) What  is  the  output  if  input  is  'interesting' ? ---> interestingly

3) What  is  the  output  if  input  is  Hi ?  ---> Hi  itself

def add(a):
	if len(a)<3:
		return a
	elif a.endswith('ing'):
		return a + 'ly'
	else:
		return a + 'ly'

a=input("Enter Input:")
add(a)

# def  f1(a):
# 	return  the  result
# # End  of  the  function			
# How  to  read  a  string
# How  to  call  f1()  function
# How  to  print  the  result


#  isalpha()  method  demo  program (Home  work)
print('Hyd'  . isalpha())  #   True
print('Rama  Rao'  . isalpha()) #True 
print('Hyd4'  . isalpha())  #   False
print('Hyd$'  . isalpha())  #  False 
print('9247'  .  isalpha())  #False
print('+-$'    .  isalpha())   #False
print('A2#'  .   isalpha())  #False
print(''  .  isalpha())   #   False
print(' '  .  isalpha())  #False


'''
isalpha()  method
---------------------
1) When  does  the  method  return  True ? 
---> When  every  character  of  the  string  is  an  alphabet

2) When  does  it  return  False  ? 
 --->  When  string  has  at  least  one  digit (or) special  character
																			    (or)
				 when  string  does  not  have  alphabets 
'''

# isdigit()  method  demo  program  (Home  work)
print('9247' . isdigit())  #   True
print('92a47' . isdigit()) # False
print('92$47' . isdigit())  #  False
print('Hyd' . isdigit()) #False
print('+-$' . isdigit())  #False
print('A2#' . isdigit()) #False
print('' . isdigit())    #  False
print(' ' . isdigit()) #False
print(9247 . isdigit()) #False


'''
isdigit()  method
--------------------
1) When  does  the  method  return  True  ? 
 --->  When  every  character  of  the  string  is  a  digit

2) When  does  it  return  False ?  
--->  When  string   has  at  least  one  alphabet  (or) special  character
																		   (or)
  when  string  does  not  have  digits 
'''


# isspace()  method  demo  program  (Home  work)
print('\n  A\t' . isspace()) #   False
print('\n  \t' . isspace())  #  True
print('\n  7\t' . isspace())  #  False
print('\n' . isspace())   #True
print('\n  $\t' . isspace())#False
print('\t' . isspace())   #True
print('' . isspace())  #   False
print(' ' . isspace())  #False



'''
isspace()  method
---------------------
1) When  does  it  return  True ? 
 ---> When  every  character  of  the  string  is  white  space  character

2) When  does  it  return  False ?  
--->  When  string  has  at  least  one  alphabet, digit (or)  special  character
																		(or)
	 when  string  does  not  have  white  spaces
'''

# isupper()  method  demo  program  (Home  work)
print('HYd' . isupper())  #   False
print('HYD' . isupper())  #  True
print('9247' . isupper())  #  False
print('RAMA  RAO' . isupper())  #True
print('+-$' . isupper())  #False
print('HYD123' . isupper())  #False
print('HYD+-$' . isupper()) #False
print('' . isupper())    #False
print('A2#' . isupper()) #False



'''
isupper()  method
----------------------
1) When  does  the  method  return  False ?
  ---> When  string  has  at  least  one  lowercase  alphabet
															(or)
								       When  string  does  not  have  uppercase  alphabets 

2) When  does  it  return  True ?  ---> When  string  does  not  have  lowercase  alphabets 
																and
							string  should  have  at  least  one  uppercase  alphabet
'''

# islower()  method  demo  program  (Home  work)
print('hyD' . islower()) #  False
print('hyd' . islower())  #  True
print('9247' . islower())   #   False
print('rama  rao' . islower()) #True
print('+-$' . islower())  #False
print('hyd+-$' . islower()) #False
print('abc123' . islower()) #False
print('' . islower())   #False
print('a2#' . islower()) #False


'''
islower()  method
---------------------
1) When  does  the  method  return  False ? 
 --->  When  string  has  at  least  one  uppercase  alphabet
																		(or)
			 When  string  does  not  have  lowercase  alphabets  

2) When  does  it  return  True ? 
 --->  When  string  does  not  have  uppercase  alphabets
																						and
								 string  should  have  at  least  one  lowercase  alphabet

3) What  is  the  difference  between  upper() , lower()  and  isupper() , islower() ?  --->											
upper() , lower()  are  conversion  methods  but  isupper() , islower()  are  conditional  
			methods  becoz  they  return  True  (or)  False
'''


# isalnum()  method  demo  program  (Home  work)
print('A7$g'  . isalnum())  #   False
print('HYD' . isalnum())  #  True
print('+-$' . isalnum())   #  False
print('hyd' . isalnum())  #tRUE
print('hYd' . isalnum()) #True
print('9247' . isalnum()) #True
print('' . isalnum())   #False
print('A7g9'  . isalnum()) #True


'''
isalnum()  method
----------------------
1) When  does  it  return  False ?  
--->  When  string  has  at  least  one  speical  character
(or)
when  string  does  not  have  alphabets  and  digits

2) When  does  it  return  True ?  --->  When  string  does  not  have  special  characters 
															and
									  when  string  has  at  least  one  alphabet  (or)  digit																			

3) What  is  isalpha()  +  isdigit()  called ?  --->  isalnum()


'''



# Find  outputs  (Home  work)
a , b , c = 25 , 10.8 , 'Hyd'
print('a  :  {}  \t  b  :  {}  \t  c  :  {}  '  .  format(a , b , c))#a:25 b:10.8 c:Hyd
print('a  :  {0}  \t  b  :  {1}  \t  c  :  {2}  ' . format(a , b , c))#a:25 b:10.8 c:Hyd
print('a  :  {2}  \t  b  :  {1}  \t  c  :  {0}  ' . format(a , b , c))#Error
print('a  :  {2}  \t  b  :  {2}  \t  c  :  {2}  ' . format(a , b , c))#Error
print('a  :  {x}  \t  b  :  {y}  \t  c  :  {z}  ' . format(x = a , y = b , z = c))#a:25 b:10.8 c:Hyd
print('a  :  {x}  \t  b  :  {y}  \t  c  :  {z}  ' . format(z = a , y = b , x = c))#Error
print('a  :  {z}  \t  b  :  {z}  \t  c  :  {z}  ' . format(z = a , y = b , x = c))#a:25 b:10.8 c:Hyd


'''
What  are  0 , 1 , 2  called ?  --->  Indexes  of  arguments  in  format()  method
'''


Write  a  program  to  determine  user 
 input  is  alphabet , digit , white space  or  special  character

1) What  are  the  three  outputs  if  input  is  'A' ? 
 ---> Alphanumeric  character , Alphabet character , Upper case  alphabet

2) What  are  the  three  outputs  if  input  is  'a' ? 
 ---> Alphanumeric  character , Alphabet character , lower case  alphabet

3) What  are  the  two  outputs  if  input  is  '7' ? 
 ---> Alphanumeric  character , digit  character

4) What  is  the  output  if  input  is  '$' ?  ---> Special  character

5) What  is  the  output  if  input  is  <spacebar> ?  ---> White  space

6) What  is  the  output  if  input  is  <tab>  key ?  ---> White  space

7) What  is  the  output  if  input   is   <enter>   key ?  ---> White  space


def recer(a):
	b=''
	for i in range(1,len(a)+1):
		b= b+ a[-i]
	return b
a=input("Enter Input:")
recer(a)

Write  a  function  to  reverse  a  string  without  slice

1) Let  input  be   Hyd
    What  is  the  output ?  --->  dyH
def reverse(a):

2)   H       y      d
      -3     -2     -1

      i       a[-i]            b
    ---------------------------------------
                                ''
     1        'd'             '' + 'd' = 'd'								
     
	 2       'y'             'd' + 'y' = 'dy'								
	 
	 3       'H'             'dy' + 'H' = 'dyH'								
  ---------------------------------------------
'''
# def  reverse(a):
# 	How  to  return  reverse  string
# # End  of  the  function	
# How  to  read  a  string
# How  to  call  reverse()  function
# How  to  print  the  result


Write  a  program  to  reverse  each  word  of  the  sentence

1) Let  input  be  Hyd  is  green  city
    What  is  the  output ?  ---> dyH si neerg ytic

2) Hint: Use  for  each  loop  and  also  slice

# def  rev_each_word(a):
# 	How  to  return  reverse  of  each  word  in  the  string
# # End  of  the  function	
# How  to  read  a  sententce
# How  to  call  reverse_each_word()  function
# How  to  print  the  result


# Write  a  program  to  sort  string  such  that  alphabets  in  alphabetical  order  and  digits  in  ascending  order

# Let  input  be  Z9K3PA7D51
# What  is  the  output ?  ---> ADKPZ13579

# 1)What  is  the  result  after  input  is  sorted ?  --->  '13579ADKPZ'

# 2) alpha = '' + 'A' + 'D' + 'K' + 'P' + 'Z'
#     digit = '' + '1' + '3' + '5' + '7' + '9'

# 3) What  is  the  result  after  alpha  and  digit  are  concatenated ?  ---> 'ADKPZ13579'

# def  alpha_digit(a):
# 		How  to  return  the  result
# # End  of the  function	
# How  to  read   string
# How  to  call  alpha_digit()  function
# How  to  print  the  result

