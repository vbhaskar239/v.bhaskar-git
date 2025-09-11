#Prime number

#17
#32 => 1 to 32


num1=35
count=0


for i in range(1,num1+1): #35
    if num1 % i==0:
        count += 1

print('prime')if count==2 else print('Not prime')


#method2
num1=45

flag=True
for i in range(2,num1):
    if num1 % i==0:
        print('Not a prime')
        break

if num1 <=1:
    

if flag==True:
  print('prime')



def check_prime(num1): #4,#15
    if num1 <=1:
        return 'Not a prime'
    
    for i in range(2,num1):
        if num1 % i==0:
            return 'Not a prime'

        return'Prime' 
print(check_prime(35))


#metod 3 =>
#24=>1,2,3,4,6,8,12,14
#25=>1,5,25
#16=>1,2,4,8,16
#17=>1,14

#24 =>range(2,24) =>2 to 23



#metod

#64 =>1*64=64
#64 =>2*32=64
#64 =>4*16=64
#64 =>8*8=64
#64 =>16*4=64
#64 =>32*2=64
#64 =>64*1=64


def check_prime(num1);
    

