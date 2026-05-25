a =10



# reference v heap na prommenou
print(id(a))
a =11
b = 11
print('------------------')
print(id(a))
print('------------------')
print(id(b))
print('------------------')
print(a is b) # true couse its same address for the value 11
listos = [1,2,3]
print(id(listos))