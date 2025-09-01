n = input('enter numbers :')
n = list(map(int,n.split(',')))
print([x for x in n if x%2==0])
