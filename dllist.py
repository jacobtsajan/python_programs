class Node:
    def __init__(self, value):
        self.data = value
        self.nextnode = None

head = None
n = int(input("Enter the number of nodes: "))
for _ in range(n):
    newNode = Node(input("Enter the value of the node: "))
    if head is None:
        head = newNode
        currentNode = head
    else:
        currentNode.nextnode = newNode
        currentNode = newNode

temp = head
while temp is not None:
    print(temp.data, end=' ')
    temp = temp.nextnode
print()