# print("Heyy I'm Ritesh")
# ritesh  = 12
# print(ritesh)


# n = int(input("Enter a number : "))
# for i in range(n,(n*10)+1,n):
#     print(f"{n} x {i//n} = {i}")

# print(dir(list))

# help(list)

# number = [1,2,3,4,5,6]
# number.append(6)
# number.append(7)
# number.append(8)
# print(number)

# list = [1,2,-2,-3,-56,0,9,94,-9]
# print("Positive number")
# for i in list:
#     if i >= 0:
#         print("+ve ",i)

#     else:
#         print("-ve ",i)    

# print("Negative number")
# for i in list:
#     if i < 0:
#         print(i)



# Find Largest Element

# list = [1,3,446,3,2,4,66,32,2]
# sum = list[0]
# idx = 0
# for i in range(len(list)):
#     if sum < list[i]:
#         sum = list[i]
#         idx = i

# print(f"Largest element is {sum} at index {idx}")        


# # find second largest

# list = [1,87,97,66,35,82,6,73,42]
# first = list[0]
# second = list[0]
# for i in list:
#     if i > first:
#         second = first
#         first = i
#     elif i > second:
#         second = i


# print(first,second)        


# Is Sorted or not

list = [1,2,3,4,5,5,6]

flag = True

for i in range(len(list)-1):
    if list[i] > list[i+1]:
        flag = False
        break

    
if flag == True:
    print("Sorted")
else:
    print("Not")