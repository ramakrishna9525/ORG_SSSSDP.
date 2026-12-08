# HOMEWORK ON 03_12



# Question: Write a program to read the number of tables and print tables from 1 to n with a time gap of 5 seconds.

# Solution:
# import timen = int(input("Enter number of tables: "))for i in range(1, n + 1):    print("Table:", i)    for j in range(1, 11):        print(i, "x", j, "=", i * j)    time.sleep(5)



# 2. Modify the program using walrus operator
# Question: Combine the lines using the walrus operator.

# Solution:
# a = 'Hyd is green city. Hyd is hitec city. Hyd is his city'index = -1while (index := a.find('is', index + 1)) != -1:    print(index)print('End')



# Output:
# 4
# 23
# 42
# 46
# End


# 3. Modify the program using index() method
# Question: Modify the find() program using index().

# Solution:
# a = 'Hyd is green city. Hyd is hitec city. Hyd is his city'start = 0
# while True:   
#  try:     
#    index = a.index('is', start)     
#    print(index)      
#   start = index + 1   
#  except ValueError:    
#     breakprint('End')



# Output:
# 4
# 23
# 42
# 46
# End


# 4. Modify the program using rfind() method
# Question: Print all occurrences of is using rfind().

# Solution:
# a = 'Hyd is green city.
#  Hyd is hitec city. 
# Hyd is his city'end = len(a)
# while True:   
#  index = a.rfind('is', 0, end) 
#    if index == -1:      
#   break    
# print(index)   
#  end = index
# print('End')



# Output:
# 46
# 42
# 23
# 4
# End


# 5. Modify the program using rindex() method
# Question: Print all occurrences of is using rindex().

# Solution:
# a = 'Hyd is green city. Hyd is hitec city. Hyd is his city'end = len(a)while True:    try:        index = a.rindex('is', 0, end)        print(index)        end = index    except ValueError:        breakprint('End')



# Output:
# 46
# 42
# 23
# 4
# End


# 6. count() method – Find outputs
# Question:
# a = 'Hyd is green city. Hyd is hitec city. Hyd is his city'
# print(a.count('is'))
# print(a.count('is', 19, 48))
# print(a.count('was'))
# print(a.count('is', 25))



# Solution:
# 4
# 3
# 0
# 2


# 7. Count spaces, tabs and newlines
# Question:
# a = 'Hyd is\tgreen\ncity.Hyd is\thitec\ncity.Hyd is\this\ncity'print(a.count(' '))print(a.count('\t'))print(a.count('\n'))



# Solution:
# 3
# 3
# 3


# 8. Find the character repeated maximum number of times
# Question: Write a function to return the first character repeated the maximum number of times.

# Input: RAMA RAO

# Output: A

# Solution:
# def mode(a):   
#  if not a:    
#     return None   
#  counts = {} 
#    for ch in a:     
#    counts[ch] = counts.get(ch, 0) + 1  
#   max_char = a[0]   
#  max_count = 0   
#  for ch, count in counts.items(): 
#        if count > max_count:   
#          max_count = count       
#      max_char = ch  
#   return max_chara = input("Enter a string: ")
# result = mode(a)print("Result:", result)



# 9. Replace first character occurrences with *
# Question: Replace every occurrence of the first character with *, except the first character itself.

# Input: babble

# Output: ba**le

# Solution:
# def replace(a):  
#   if len(a) == 0: 
#        return a  
#   b = a[0] + a[1:].replace(a[0], '*')  
#   return ba = input("Enter a string: ")
# result = replace(a)
# print("Result:", result)



# 10. split(':') – Find outputs
# Question:
# a = '15:36:48'
# print(a.split(':'))
# print(a)



# Solution:
# ['15', '36', '48']
# 15:36:48


# 11. split() with newline and spaces
# Question:
# a = 'Hyd\nis green\tcity'
# print(a.split(' '))
# print(a.split())
# print(a.split('green'))
# print(a.split(''))



# Solution:
# ['Hyd\nis', 'green\tcity']

# ['Hyd', 'is', 'green', 'city']

# ['Hyd\nis ', '\tcity']

# ValueError: empty separator


# 12. split() with tab
# Question:
# a = 'Hyd\tis\tgreen\tcity'
# print(a.split('\t'))
# print(a.split())
# print(a.split(' '))



# Solution:
# ['Hyd', 'is', 'green', 'city']

# ['Hyd', 'is', 'green', 'city']

# ['Hyd\tis\tgreen\tcity']


# 13. split() with multiple spaces
# Question:
# a = 'Hyd   is   green   city'print(a.split())print(a.split(' '))



# Solution:
# ['Hyd', 'is', 'green', 'city']

# ['Hyd', '', '', 'is', '', '', 'green', '', '', 'city']


# 14. split('.') – Find output
# Question:
# a = 'www.gmail.com'print(a.split('.'))



# Solution:
# ['www', 'gmail', 'com']


# 15. Evaluate an expression containing only + symbols
# Question: Write a program to evaluate an expression containing only + symbols.

# Input: 23 + 456 + 7 + 8912

# Output: 9398

# Solution:
# def evaluate(a):  
#   values = a.split('+')  
#   total = 0    for i in values:   
#      total = total + int(i.strip()) 
#    return totala = input("Enter expression: ")
# result = evaluate(a)
# print("Result:", result)



# 16. Convert time string into seconds
# Question: Write a function to convert time into seconds.

# Input: 15:38:46

# Output: 56326

# Solution:
# def time_to_seconds(a):
#     h, m, s = map(int, a.split(':')) 
#   if 0 <= h <= 23 and 0 <= m <= 59 and 0 <= s <= 59:  
#       return h * 3600 + m * 60 + s  
#   return "Invalid time"
# a = input("Enter time (hh:mm:ss): ")
# result = time_to_seconds(a)
# print("Seconds:", result)



# 17. join() method demonstration
# Question:
# a = ['15', 'Aug', '1947']
# print('-'.join(a))
# print(''.join(a))
# print(' '.join(a))
# print(a.join(':'))
# print(join(a))



# Solution:
# 15-Aug-1947

# 15Aug1947

# 15 Aug 1947

# AttributeError: 'list' object has no attribute 'join'

# NameError: name 'join' is not defined


# 18. join() – Find outputs
# Question:
# a = ['15', '36', '48']
# print(':'.join(a))b = ('Hyd', 'is', 'green', 'city')
# print(' '.join(b))c = {'10', '20', '15', '25', '52'}
# print(','.join(c))d = ['www', 'gmail', 'com']
# print('.'.join(d))e = [15, 36, 48]
# print(':'.join(e))f = ['Sankar', 'Dayal', 'Sarma']
# print(''.join(f))g = range(5)print('-'.join(g))



# Solution:
# 15:36:48

# Hyd is green city

# 10,20,15,25,52


# The set output can appear in a different order because sets are unordered.
# www.gmail.com

# TypeError: sequence item 0: expected str instance, int found

# SankarDayalSarma

# TypeError: sequence item 0: expected str instance, int found


# 19. startswith() method – Find outputs
# Question:
# a = 'Hyderabad is green city'
# print(a.startswith('Hyd'))
# print(a.startswith('Sec'))
# print(a.startswith('hyd'))
# print(a.startswith('green', 13))
# print(a.startswith('is', 10, 20))



# Solution:
# True
# False
# False
# True
# True


# 20. endswith() method – Find outputs
# Question:
# a = 'Hyd is green city'
# print(a.endswith('city'))
# print(a.endswith('town'))
# print(a.endswith('green', 3, 12))
# print(a.endswith('green', 3, 13))
# print(a.endswith(' ', 3, 13))
# print(a.endswith('city', 13))



# Solution:
# True
# False
# True
# False
# True
# True


# 21. Append ing or ly to input string
# Question:
# - Append ing to the input string.
# - Append ly if the string already ends with ing.
# - Leave the string unchanged if it contains fewer than three characters.
# Examples:
# interest     → interesting
# interesting  → interestingly
# Hi           → Hi


# Solution:
# def add(a):  
#   if len(a) < 3:    
#     return a   
#  elif a.endswith('ing'): 
#        return a + 'ly'   
#  else:       
#  return a + 'ing'
# a = input("Enter a string: ")
# result = add(a)
# print("Result:", result)




# 22. isalpha() method – Find outputs
# Question:
# print('Hyd'.isalpha())
# print('Rama  Rao'.isalpha())
# print('Hyd4'.isalpha())
# print('Hyd$'.isalpha())
# print('9247'.isalpha())
# print('+-$'.isalpha())
# print('A2#'.isalpha())
# print(''.isalpha())
# print(' '.isalpha())



# Solution:
# True
# False
# False
# False
# False
# False
# False
# False
# False


# 23. isdigit() method – Find outputs
# Question:
# print('9247'.isdigit())
# print('92a47'.isdigit())
# print('92$47'.isdigit())
# print('Hyd'.isdigit())
# print('+-$'.isdigit()
# print('A2#'.isdigit())
# print(''.isdigit())
# print(' '.isdigit())
# print(9247 .isdigit())



# Solution:
# True
# False
# False
# False
# False
# False
# False
# False

# AttributeError: 'int' object has no attribute 'isdigit'


# 24. isspace() method – Find outputs
# Question:
# print('\n  A\t'.isspace())
# print('\n  \t'.isspace())
# print('\n  7\t'.isspace())
# print('\n'.isspace())
# print('\n  $\t'.isspace())
# print('\t'.isspace())
# print(''.isspace())
# print(' '.isspace())



# Solution:
# False
# True
# False
# True
# False
# True
# False
# True


# 25. isupper() method – Find outputs
# Question:
# print('HYd'.isupper())print('HYD'.isupper())print('9247'.isupper())print('RAMA  RAO'.isupper())print('+-$'.isupper())print('HYD123'.isupper())print('HYD+-$'.isupper())print(''.isupper())print('A2#'.isupper())



# Solution:
# False
# True
# False
# True
# False
# True
# True
# False
# True


# 26. islower() method – Find outputs
# Question:
# print('hyD'.islower())
# print('hyd'.islower())
# print('9247'.islower())
# print('rama  rao'.islower())
# print('+-$'.islower())
# print('hyd+-$'.islower())
# print('abc123'.islower())
# print(''.islower())
# print('a2#'.islower())



# Solution:
# False
# True
# False
# True
# False
# True
# True
# False
# True


# 27. isalnum() method – Find outputs
# Question:
# print('A7$g'.isalnum())
# print('HYD'.isalnum())
# print('+-$'.isalnum())
# rint('hyd'.isalnum())
# print('hYd'.isalnum())
# print('9247'.isalnum())
# print(''.isalnum())
# print('A7g9'.isalnum())



# Solution:
# False
# True
# False
# True
# True
# True
# False
# True


# 28. format() method – Find outputs
# Question:
# a, b, c = 25, 10.8, 'Hyd'
# print('a : {} \t b : {} \t c : {}'.
# format(a, b, c))
# print('a : {0} \t b : {1} \t c : {2}'.format(a, b, c))
# print('a : {2} \t b : {1} \t c : {0}'.format(a, b, c))
# print('a : {2} \t b : {2} \t c : {2}'.format(a, b, c))
# print('a : {x} \t b : {y} \t c : {z}'.format(x=a, y=b, z=c))
# print('a : {x} \t b : {y} \t c : {z}'.format(z=a, y=b, x=c))
# print('a : {z} \t b : {z} \t c : {z}'.format(z=a, y=b, x=c))



# Solution:
# a : 25     b : 10.8     c : Hyd

# a : 25     b : 10.8     c : Hyd

# a : Hyd    b : 10.8     c : 25

# a : Hyd    b : Hyd      c : Hyd

# a : 25     b : 10.8     c : Hyd

# a : Hyd    b : 10.8     c : 25

# a : 25     b : 25       c : 25


# 29. Identify alphabet, digit, whitespace or special character
# Question: Write a program to determine whether the user input is an alphabet, digit, whitespace or special character.

# Examples:
# A → Alphanumeric character
#     Alphabet character
#     Upper case alphabet

# a → Alphanumeric character
#     Alphabet character
#     Lower case alphabet

# 7 → Alphanumeric character
#     Digit character

# $ → Special character

# Space → White space
# Tab → White space
# Enter → White space


# Solution:
# def check(a):  
#   if a == '' or a.isspace():     
#    print("White space")   
#  elif a.isalnum():  
#       print("Alphanumeric character")   
#      if a.isalpha():          
#   print("Alphabet character")      
#       if a.isupper():              
#   print("Upper case alphabet")     
#        elif a.islower():          
#       print("Lower case alphabet")     
#    elif a.isdigit():           
#  print("Digit character")   
#  else:        
# print("Special character")
# a = input("Enter a character: ")
# check(a)



# 30. Reverse a string without using slice
# Question: Write a function to reverse a string without using slicing.

# Input: Hyd

# Output: dyH

# Solution:
# def reverse(a):  
#   b = ''    for i in range(1, len(a) + 1):    
#     b = b + a[-i]   
#  return ba = input("Enter a string: ")
# result = reverse(a)
# print("Reverse:", result)



# 31. Reverse each word of the sentence
# Question: Write a program to reverse each word of the sentence.

# Input: Hyd is green city

# Output: dyH si neerg ytic

# Solution:
# def rev_each_word(a):  
#   b = []    for word in a.split(): 
#        b.append(word[::-1])   
#  return ' '.join(b)a = input("Enter a sentence: ")
# result = rev_each_word(a)
# print("Result:", result)



# 32. Sort alphabets and digits separately
# Question: Write a program to sort the string such that alphabets are in alphabetical order and digits are in ascending order.

# Input: Z9K3PA7D51

# Output: ADKPZ13579

# Solution:
# def alpha_digit(a):    alpha = ''   
#  digit = ''    for ch in sorted(a):   
#      if ch.isalpha():         
#    alpha = alpha + ch        
# elif ch.isdigit():    
#         digit = digit + ch   
#  return alpha + digita = input("Enter a string: ")
# result = alpha_digit(a)
# print("Result:", result)



# 33. replace() method demonstration
# Question:
# a = 'Hyd  is  green  city.  
# Hyd  is  hitec  city.  
# Hyd  is  his  city'

# b = a.replace('is', 'was')
# print(b)
# print(a)



# Solution:
# Hyd  was  green  city.  Hyd  was  hitec  city.  Hyd  was  hwas  city

# Hyd  is  green  city.  Hyd  is  hitec  city.  Hyd  is  his  city