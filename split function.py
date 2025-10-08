#split function
s="The Sky is Blue and ocean is Blue"
print(s.split())
print(s.split("Blue"))
print(s.split("Sky"))
print(s.split('u'))
print(s.split('D'))


#join function
l=['The Sky is Blue and ocean is Blue']
print("@".join(l))


#chr()-it returns character of ASCII number
#ord()-it returns ASCII value of character
print(ord("A"))
print(chr(65))
print(chr(128514))


#string checking functions
print("Codegnan".islower())
print("codegnan".islower())
print("CODEGNAN".isupper())
print("Codegnan".isalpha())
print("CodeGnan".isalnum())
print("Code123Gnan".isalnum())
print("123".isalnum())
print("Codegnan".istitle())
print("1234".isdigit())


#membership operator
#in, not in
print("k" in "Engineer")
print("k" not in "Engineer")

#string comparision
s1="abcd"
s2="abcde"
print(s1==s2)
print(s1>s2)
print(s1<s2)
print("ABC"<"abc")

#identity operator
s1="abcd"
s2="abcd"
print(id(s1), id(s2))
print(s1==s2)
print(s1 is s2)
