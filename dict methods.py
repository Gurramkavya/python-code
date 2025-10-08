##popitem(),pop(key), clear()
d={"batch":39, "Course":"PFS", "lang":"Python"}
print(d.popitem())
print(d.pop("Course"))
print(d)
d.clear()
print(d)

#key
d={"batch":39, "Course":"PFS", "lang":"Python"}
print(list(d.keys())[0])

t=(10,20,[1,2,3,4], 30)
t[2].append(100)
print(t)

