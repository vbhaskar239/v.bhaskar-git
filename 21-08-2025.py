# db_username='bhaskar'
# db_password='vaddebhaskar'
# remaining_chances=3

# while remaining_chances >0:
#     input_username=input('Enter username')
#     input_password=input('Enter password')


#     if db_username==input_username and db_password==input_password:
#         print('Login successful')
#     else:
#         remaining_chances -=1
#         print('Login failed')
#         if remaining_chances==0:
#             print('Please try after 24 hrs')



        
#1476
#Metod 1

# num1=1476
# str_num1=str(num1)#'1476'


# print(len(str_num1))
# sum=0

# for i in str_num1:
#     sum=sum+int(i)

# print(sum)



#Method 2
num1=1476


#1476 => rem=6,flr_div=147
#147  => rem=7'flr-div=14
#14   => rem=4,flr_div =1
#1    => rem=1,flr_div=0


#6741

#num1=1476
# while   num1 > 0:
#       digit=num1 %  10
#       print(digit)
#       sum+=digit
#       num1=num1 // 10
#       count += 1      


#6
#67
#674 =>
#6741 

# num1=-1476
# rev_num=0
# num1=num1 * -1
# print(num1)

    
# while num1 > 0:
#         digit =num1 % 10
#         print(digit)
#         rev_num=rev_num * 10 + digit 
#         num1 =num1 // 10



# print(rev_num * -1)


num1=35
count=0


for i in range(1, num1 + 1): #35
    if num1 % i ==0:
        count +=1


print('Prime') if count==2 else print('Not Prime')