numbers = [10, 20, 30, 40, 50]
#print() (numbers[1:4])

tup = (1, 2, 2, 4)
print(tup)


dic = {"id": 1, "id2" : 3}
print(dic)

ls = [1, 2, 4, 7, 0, 8, 5]
print(ls.sort())
print(sorted(ls))
print(ls)

#Ans3:
sentence = "new settle new cancel new settle"
ls = sentence.split()
empty_dic = {}
for each in ls:
        empty_dic[each] = empty_dic.get(each, 0) + 1
print(empty_dic)    


#dIC2 = {["NAME"]:1, ["iD"]:2}
#print(dIC2)


ids = ["A102", "A101", "A102", "A103", "A101", "A105", "A103", "A105"]
# expected: ['A102', 'A101', 'A103']

seen_list = []
[seen_list.append(each) for each in ids if each not in seen_list]
print(seen_list)
print(dict.fromkeys(ids))
print(list(dict.fromkeys(ids)))   