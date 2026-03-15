from dinar import DynArray

dinar = DynArray(1, 2, 3, 4, 5, 6, 7, 8)

# 1
print(dinar.capacity())
print("-----------------------------")
# 2
print(dinar.size())
print("-----------------------------")
# 3
dinar.append(24)
for x  in range(10):
    dinar.append(x)
print(dinar)
print(dinar.size())
print(dinar.capacity())
print("-----------------------------")
# 4
print(dinar.get(4))
print("-----------------------------")
# 5
dinar.insert(3, 10)
print(dinar)
print(dinar.size())
print("-----------------------------")
# 6
dinar.remove_at(3)
print(dinar)
print(dinar.size())
print("-----------------------------")
# 7
dinar.set(1, 333)
print(dinar)
print(dinar.size())