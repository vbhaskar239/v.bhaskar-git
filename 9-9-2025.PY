# num1=[1,2,1,3,4,5,5,1]
# print(list(dict.keys(dict.fromkeys(num1))))

# d=[]
# u=[]

# for i in num1:
#     if num1.count(i)>1:
#         if i not in d:
#             d.append(i)
#     else: u.append(i)

# print("duplicate: ",*d)
# print("unique: ",*u) # * unpacked that is without brackets

# num=[1,1,1,2,3,4,5,5]
# duplicate=[]
# unique=[]
# dictionary={}
# for i in num:
#     if i not in dictionary:
#         dictionary[i]=1
#     else:dictionary[i]+=1
# for i in dictionary:
#     if dictionary[i]>1:
#         duplicate.append(i)
#     else:
#         unique.append(i) 

# print("duplicate: ",*duplicate)
# print("unique: ",*unique)



# num=[1,1,1,4,3,2,5,5]
# list1=[]

# for i in num[::-1]:
#      list1.append(i) 

# print(list1)


# num=[1,1,1,4,3,2,5,5]
# i=0
# j=len(num)-1
# while i<j:
#      num[i],num[j]=num[j],num[i]
#      j-=1
#      i+=1
# print(num)

l=[100,1000,999,99,9,10]
le=len(l)-1
maxx=l[0]
minn=l[0]

for i in range (0,le):
    if l[i]>maxx:
        maxx=l[i]
          
    elif l[i]<minn:
        minn=l[i]
print(maxx,minn)



