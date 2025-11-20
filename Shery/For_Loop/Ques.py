# # 1. Accept an integer and Print hello world n times
# num = int(input("Enter a number: "))

# for i in range(num):
#     print('Hello Ritesh')



# 2. Print natural number up to n

# num = int(input("Enter a Number : "))
# for i in range(1,num+1):
#     print(i)


# 3.  Reverse for loop. Print n to 1
# n = int(input('Enter a number : '))
# for i in range(n,0,-1):
#     print(i)


#  Take a number as input and print its table  // range(start, stop, step)

# t = int(input("Enter a Nnumber : "))

# for i in range(1,11,1):
#     print(f"{t} * {i} = {t*i}")



# 4.  Sum up to n terms 

# num = int(input("Enter a number : "))
# sum = 0
# for i in range(0,num+1):
#     sum += i

# print(f"Sum of first {num} natural numbers is: {sum}")

# 5. Factorial of a number

# num = int(input("Enter a number : "))
# fact = 1
# for i in range(1,num+1):
#     fact *= i

# print(fact)   



# 7.  Print all the factors of a number
# num = int(input("Enter a number to find its factors: "))
# print(f"\nThe factors of {num} are:")
# for i in range(1,num+1):
#     if num % i == 0:
#         print(i)



"""8.Accept a number and check if it a perfect number or not. 
A number whose sum of factors is equal to the number itself 
Ex -  6 = 1, 2, 3 = 6 """

# num = int(input("Check Whether your number is perfet or not: "))
# cnt = 0
# for i in range(1,num):
#     if num % i == 0:
#         cnt += i

# if cnt == num:
#     print(f"YES, your number is perfect { cnt}")
# else:
#     print("Not a perfect number")    


# 9.Check wether the number is prime or not

# n = int(input("Enter a number : "))
# cnt = 0
# for i in range(1,n+1):
#     if n % i == 0:
#         cnt += 1

# if cnt == 2:
#     print("Your Number is Prime ")
# else:
#     print("Not a Prime ")    


# 10 .  Reverse a string without using in build functions

# a = 'Ritesh'
# b = ""
# print(a[::-1])
# for i in range(len(a)-1,-1,-1):
#     print(a[i],i)
#     b += a[i]
# print(b)    



# 11. Check string is Pallindrome or not

# n = 'NAMAN'
# b = ""
# for i in range(len(n)-1,-1,-1):
#     b += n[i]

# if b == n:
#     print("Palindrome")
# else:
#     print("Not a Palindrome")    



""" 12.Count all letters, digits, and special symbols from a given 
string 
Given: str1 = "P@#yn26at^&i5ve" 
Expected Outcome: 
Total counts of chars, digits, and symbols 
Chars = 8 
Digits = 3 
Symbol = 4 """

n = "P@#yn26at^&i5ve"
char = 0
digit = 0
spclchar = 0
for i in n:
    if i.isalpha():
        char += 1
    elif i.isdigit():
        digit += 1
    else:
        spclchar += 1        

print(f"Chars = {char} \nDigits = {digit} \nSymbol = {spclchar}")
