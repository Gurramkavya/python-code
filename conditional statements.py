"""#check number is zero
n=int(input())
if n==0:
    print("Number is zero")
print("program done")

#problem
available_stock= int(input())
price= int(input())
select_product=int(input())
amount=int(input())
if select_product < available_stock and select_product*price <= amount:
    print("remaining amount:", amount-select_product*price)
else:
    print("Insufficient")

#check wheather the number is even or odd
num=int(input())
if num%2==0:
    print("Even")
else:
    print("Odd")

#reading two variables at a time
n1,n2=(map(int,input().split()))
print(n1)
print(n2)"""

#check wheather number is +ve or -ve
num=int(input())
if num>0:
    print("Positive")
else:
    print("Negative")
    

