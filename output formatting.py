"""#output formatting
#1. old syle output formatting - union comma
name= "Kavya"
age= 22
print("Name is", name, "and age is" , age+5)

#Modulo operator output formatting
#Access specefiers
# %d- integers
# %f- float
# %s- string
name= "Kavya"
age= 22
print("Name is %s and age is %d" %(name, age))"""

#dot format
name="Kavya"
age=22
print("Name is {} and age is {}".format(name,age))
print("Name is {} and age is {}".format(age,name))
print("Name is {1} and age is {0}".format(name,age+5))

#f-format
name="Kavya"
age=22
percentage=95.2568
print(f"Name is {name} and age is {age} and i have {percentage}")
print(f"Name is {name} and age is {age} and i have {percentage:.2f}")
num= 1
print(f"{num:{5}d}")
print(f"{num:0{5}d}")

