#Find duplicate charactes in list without using a dictionary
characters = ['I', 'I', 'T', 'S', 'H', 'L', 'T' , 'M', 'N', 'M']
empty_list = []
for i in range(0, len(characters)):
    for j in range(i+1, len(characters)):
        if characters[i] == characters[j]:
            if characters[i] not in empty_list:
                empty_list.append(characters[i])
print(empty_list)        


        