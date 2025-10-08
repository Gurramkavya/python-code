#String accessing and slicing
s= "Codegnan"
print(s[0])
print(s[-2])
print(s[-1])
print(s[2:5])
print(s[4:])
print(s[:4])
print(s[8:7])
print(s[6:2:-1])
print(s[-4::-1])
print(s[:4:-1])
print(s[::-1])
print(s[::1])
print(s[:-1])


#string operations
#concatenation by using '+' operator
s1="code"
s2="gnan"
print(s1+s2)
print(s1+" "+s2)

#string repetition using "*" operator
s1="code"
print(s1*100)

a= "*"
print(a*1)
print(a*2)
print(a*3)
print(a*4)
print(a*5)
print(a*6)

#string reading from user
s=input
print(s)

#string methods


s="TechMahendra"
lower_string=s.lower()
print("Lower case conv:", lower_string)
print("Upper case conv:", s.upper())
print("Title case conv:", s.title())
print("Capitalize case conv:", s.capitalize())
print("Swap case conv:", s.swapcase())
