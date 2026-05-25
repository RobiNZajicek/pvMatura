class SingleNode:
    def __init__(self, value,left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

root = SingleNode(1)
b = SingleNode(2)
c = SingleNode(3)
root.left = b
root.right = c

# root(1)
#   /  \
#  2    3

def display():
    print('->'.join([str(root.value), str(root.left.value), str(root.right.value)]))

display()