"""#write a program to find greater number b/w 2 numbers
num1=int(input())
num2=int(input())
if num1>num2:
    print(f"{num1} is bigger")
else:
    print(f"{num2} is bigger")

#write a program to find greater number b/w 3 numbers
num1=int(input())
num2=int(input())
num3=int(input())
if num1>num2 and num1>num3:
    print(f"{num1} is bigger")
elif num2>num3 and num2>num1:
    print(f"{num2} is bigger")
else:
    print(f"{num3} is bigger")

# +ve even or +odd or -ve even or -ve odd
n=int(input())
if n%2==0 and n>0:
    print(f"{n} is +ve even")
elif n%2==1 and n>0:
    print(f"{n} is +ve odd")
elif n%2==0 and n<0:
    print(f"{n} is -ve even")
elif n%2==1 and n<0:
    print(f"{n} is -ve odd")
else:
    print(f"{n} is zero")

#write a program to find the largest of three numbers
num1=int(input())
num2=int

#check wheather the element present in list or not
lst=list(map(int,input().split()))
num=int(input())
if num in lst:
         print(f"{num} present in lst")
else:
    print(f"{num} not present in lst")"""

#calculate electricity bill
units=int(input())
if units>100 and units<=100:
    print(units * 1.5)
elif units>100 and units<=300:
    print(units * 2.5)
else:
    prints(units * 4)

