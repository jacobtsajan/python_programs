Fib=[]
n = int(input("enter the limit :"))
a,b = 0,1
for i in range(n):
    Fib.append(a)
    a,b = b,a+b
print(Fib)
print(b)    