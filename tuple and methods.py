#index based and sliceable
t=(1,2,3,[10,20,30], "Codegnan")
print(t[2],t[-2],t[-4])
print(t[-1:2:-1])
print(t[-1:2:1])
print(t[3:-4:-1])


#single element representation in tuple
t=(29)
t2=(20,)
print(type(t),type(t2))


#Tuple operations
#concatenation operation
t1=(1,2,3)
t2=('A' , "b")
t3=(t1+t2)
print(t3)

#repetition operations
t1=(1,2,3)
t=t1*3
print(t)

#tuple methods
t=(1,2,3,[10,20,30],"Codegnan")
ind=t.index(3)
count=t.count(3)
print(ind,count)

#builtin functions
#len(),min(),max(),sum()
t=(1,2,3,4,5)
print(len(t),min(t),max(t),sum(t))

#conversion datatypes
#string to list
#string to tuple
s="Codegnan"
print(list(s))
print(tuple(s))

#tuple to list conversion
t=(1,2,3,4,5)
print(list(t))

#tuple to string conversion
t=(10,20,30,40,50)
print(str(t))

