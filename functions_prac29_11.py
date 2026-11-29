def palindrome(n):
    org=n
    rev=0
    while n>0:
        digit=n%10
        n=n//10
        rev=rev*10+digit
    if rev==org:
        return True
    else:
        return False
n=int(input("Enter Input:"))
print(palindrome(n))


# num=int(input("Enter Any Number:"))
# factorial=1
# for i in range(1,num+1):
#     factorial=factorial*i
# print('Factorial of:',num,'is',factorial)

# import fact()
# num=int(input("Enter in input"))
# i=1
# factorial=1
# while i<num:
#     for i in range(1,num+1):
#         i=i+1
#         factorial=factorial*i
#     #i=i+1
#     print("Factorial of",factorial)



    # Write  a  function  to  return  largest  of  two  numbers.
    #    Use  the  function  to  determine  largest  of  three  numbers
    #    Input :  10 , 20 , 15
    #    Output :  20
def large(a,b):
    if a>=b:
        return a
    else:
        return b
x=int(input("Enter Number:"))
y=int(input("Enter Number"))
z=int(input("Enter Number"))
result=large(x,y)
final=large(result,z)
print("Largest",final)

