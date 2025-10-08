#set to list, string, tuple, conversions
s= set(map(int, input().split()))
print(s)
print("string conv:", str(s)[:5])
print("tuple conv:", tuple(s))
print("list conv:", list(s))
print("set conv:", set(s))
