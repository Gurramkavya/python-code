d={1:"A", "A":1, "Hi": "Hello", (1,2,3): (10,20,30), 12.241:10.00}
print(d)

#example
#duplicate keys
d={1:"A", "A":1, "Hi": "Hello", (1,2,3): (10,20,30), 12.241:10.00, 1:'Z'}
print(d)

#example
#list can't be used as key
d={1:"A", "A":1, "Hi": "Hello", (1,2,3): (10,20,30), 12.241:10.00, 1:'Z'}##type error: unhasable list
print(d) ##list

#value access by passing keys
d={1:"A", "A":1, "Hi": "Hello", (1,2,3): (10,20,30), 12.241:10.00, 1:'Z'}
print(d[1])
print(d["A"])

#update values and items
d[1]='x'
print(d[1])
d['1']='x'
print(d['1'])
print(d)

#empty dictionary representation
d1={}
d2=dict()
print(type(d1), type(d2))

##Methods
#get(key,default)
d={1:"A", "A":1, "Hi": "Hello", (1,2,3): (10,20,30), 12.241:10.00, 1:'Z'}
print(d.get(1))
print(d.get(10))
print(d.get(10, 'key not present'))
print(d.get(10,0))

#update(new_dict)
d1={"batch":39, "Course":"PFS"}
d2={"Course":"JFS", "lang":"java"}
d1.update(d2)
print(d1)

##popitem(),pop(key), clear()
d1={"batch":39, "Course":"PFS", "lang":"Python"}
print(d.popitem())



