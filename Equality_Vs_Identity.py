# a = [1, 2, 3]
# b = [1, 2, 3]

# print(a == b)  # True, because the contents are the same

# a = [1, 2, 3]
# b = a

# print(a is b) # True, because both variables point to the same object in memory


a = [10, 20]
b = a
c = [10, 20]

print(id(a)) # Id of a and Id of b will be the same because they point to the same object in memory
print(id(b))
print(id(c)) # Id of c will be different because it is a different object in memory, even though the contents are the same