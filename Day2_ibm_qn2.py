list1 = [1, 2, 3]
list2 = [4, 5, 6]

print("1st way - Using extend method of list")
list1.extend(list2)
print(list1)

list1 = [1, 2, 3]
list2 = [4, 5, 6]
print("2nd way - Using append method of list")
for each in list2:
    list1.append(each)
print(list1)


list1 = [1, 2, 3]
list2 = [4, 5, 6]
print("3rd way - Using +")
list1 = list1 + list2
print(list1)



list1 = [1, 2, 3]
list2 = [4, 5, 6]
print("4th way - Using *")
print([*list1, *list2])