a = [1]
b = [2, 3]
c = [1, 2, 3]
print(a + b)
needs_object = c[0]
c.remove(c[-1])
print(needs_object)
print(c)