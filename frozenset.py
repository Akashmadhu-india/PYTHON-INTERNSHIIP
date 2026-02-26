set = frozenset([10,20,30,40,50])
print(set)
set.add(60)
set.discard(40)
a={10,20,30,[40,50]}
print(a)
b={10,20,30,(40,50)}
print(b)
c={10,20,30,{40,50}}
print(c)