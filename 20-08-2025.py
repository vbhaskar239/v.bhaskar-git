# for i in range(1,n+1):
#     sum+i
# print(sum)
n=1

# while n!=51:
#     print(n)

# while n>0:
#     n=int(input("enter a number:"))

# while True:
#     num1=int(input("Enter a positive number"))
#     print(num1)
#     if num1<=0:
#         print('Non positive number enter')
#         break

while True:
    print("Enter your check")
    print("1.find square of a number")
    print("2.find cube of a number")
    print("3.exit")
    m=input("Enter your choice:")


    if m=='1':
        print("Enter the number list went to find square of")
        n=int(input())
        print(N**2)


    elif m=='2' or m=='cube':
     print("Enter your number")
     N=int(input())
     print(N**3)

    else:
       print("invalid input")
       break