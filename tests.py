from dinar import DynArray

dinar_test_int = DynArray(23, 16, 8, 9, 10)

# Append test
dinar_test_int.append('huba-buba')
print("-----------------------------")

# Get test
dinar_test_int.get(20)
print("-----------------------------")

# Set test
dinar_test_int.set(20, 1)
dinar_test_int.set(0, 'sour stripes')
print("-----------------------------")

# Insert test
dinar_test_int.insert(20, 0)
dinar_test_int.insert(0, 'beeee')
print("-----------------------------")

# Remove test
dinar_test_int.remove_at(90)
for x in range(20):
    dinar_test_int.remove_at(0)
print(dinar_test_int)