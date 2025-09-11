#153 =>1+125+27=153
#1642=>1+1296+256+16 =>Not wm strong Number

# num1=153
# count=0
# while num1 > 0:
#     #digit=num1 // 10

#  print(count)

#  num1=dup_num1



#  sum=0
#  while num1 % 10:
#   digit=num1 % 10
#   print(digit)
#   sum+=digit**count
#   num1=num1//10



#   num1=dup_num1





#   num1=8208
#   dup_num1 =num1
#   count=len(str(num1))

#   sum=0
#   w


# armstrong number

num1 = 8208
dup_num1 = num1
count = len(str(num1))

sum = 0
while num1 > 0:
    digit = num1 % 10
    print(digit)
    sum += digit ** count
    num1 = num1 // 10


num1 = dup_num1

if sum == num1:
    print('Armstrong number')
else:
    print('Not armstrong number')


num1 = 8208
dup_num1 = num1
count = 0

while num1 > 0:
    # digit = num1 % 10
    count += 1
    num1 = num1 // 10

print(count)

num1 = dup_num1

sum = 0
while num1 > 0:
    digit = num1 % 10
    print(digit)
    sum += digit ** count
    num1 = num1 // 10


num1 = dup_num1

if sum == num1:
    print('Armstrong number')
else:
    print('Not armstrong number')



    num1=10
    num2=20
    #Method 1
    num1,num2=num2,num1
    #Method 2 =>using 3rd variable
    num1=10
    num2=20

    temp=num2
    num2=num1
    num1=temp


    #Method 3
    num1=10
    num2=20


    num1=num1+num2#num1=30
    num2=num1-num2#num2=10
    num1=num1-num2#num1=20
