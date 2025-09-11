# list1=[1,2,3,4,5,6]
# list1.pop(3)
# print(list1)

# list1.pop()
# print(list1)

# list1.pop()
# print(list1)

# list1.pop()
# print(list1)

l=[2,1,3,2,3,2,2,4]
tar=2

# for i in l:
#     if i==tar:
#         l.remove(2)
#     else:
#         pass

# print(l)

j=0
for i in l:
    if i==tar:
        
        l.pop(j)
        j+=1
    else:

        j+=1

print(l)

# l=[2,1,3,2,3,2]
# tar=2
# option:[1,3,3]

# for i in range(len(1)):
#     if l[i]==tar:
#         l.pop(i)


