# 1.  Separate each digit of a number and print it on the new line

# n = int(input("Enter a number: "))
# while n > 0:
#     digit = n % 10
#     print(digit)
#     n = n // 10


# 2 . Accept a number and print its reverse 

# num = int(input("Enter a number: "))
# reverse = 0 
# while num > 0:
#     digit = num % 10
#     reverse = reverse * 10 + digit
#     num = num // 10   
# print("Reversed number:", reverse)

# 3.  Accept a number and check if it is a pallindromic number (If number and its reverse are equal)

num  = int(input("Enter a number: "))
copy = num
rev = 0
while num > 0:
    rev = rev * 10 + num % 10
    num //= 10
    
if copy == rev:
    print('Palindrome')    
else:
    print('NOt')    