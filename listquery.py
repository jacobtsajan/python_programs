'''Given a list of queries with the format start, end and value [start, end, value] and a number n that represent the number of elements in the result list, A with n elements all zeroes.

Manipulate the list A for each query by adding value to indices from stat to end, inclusive.

The output is the highest value in the final list.'''

n = int(input("Enter the size: "))
A = [0] * (n+1)
q = [[1, 5, 4], [4, 8, -7], [6, 9, 1]]

for first, last, value in q:
    A[first] += value
    A[last + 1] -= value



    for i in range(first, last + 1):
        
            A[i] += value

print("Final array:", A)
print("Maximum value in the array:", max(A))



