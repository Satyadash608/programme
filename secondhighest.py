#second highest elelment from the list
in_list = [int(x) for x in input("enter the numbers separatedly").split()]
unique = []
for item in in_list:
    if item not in unique:
        unique.append(item)
unique.sort()
print(unique[-2])
print(unique)
