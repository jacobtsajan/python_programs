Fib=[]
n = int(input("enter the limit :"))
a,b = 0,1
for i in range(n):
    Fib.append(a)
    a,b = b,a+b
print(Fib)    
even = [n for n in Fib if not n%2]
print(even)
print(sum(even))
