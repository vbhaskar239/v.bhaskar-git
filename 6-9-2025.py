#
set1={2,3,4,(1,2,3)}
#add
set1.add(2)
print(set1)



#remove
set1.remove(2)
set1.discard(2)


#clear()
#pop()


s={10,20,30}
removed_element=s.pop()

print("Removed:",removed_element)
print("Remaining set:", s)

set1 ={2,3, 'str', 'str2',4,5}
print(set1.pop())
print(set1.pop())
print(set1.pop())
print(set1.pop())
print(set1.pop())
print(set1.pop())



set1={1,2,3,4,5,6}
set2={5,6,7,8,9,10}

#1,2,3,4,5,6,7,8,9.10
print(set1.symmetric_difference(set2))

set1={1,2,3}
set2={5,4,3}

print(set1.issuperset(set2))
print(set1.issubset(set2))
print(set2.issuperset(set1))


set1={1,2,3}
set2={5,4,3}

print(set1.union(set2))
print(set1-set2)

tup1=(1,2,3,4)
tup1+=(5,6)
#tup1=tup1+(5,6)
print(tup1)


tup1=(1,2,3,4)
tup1+=(6,5)
#tup1=tup1+(5,6)
print(tup1)




dict1= {
    '1':A
     
}


keys=['a','b']
values=[1,2,3]
print(dict(zip(keys,values)))

target='A'
for i in dict1:
    if dict1[i]== 'A':

