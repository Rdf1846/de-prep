# count number of characters in str using dictionary
word = "banana"
count = {}
for ch in word:
    if ch in count:
        count[ch] = count[ch] + 1
    else:
        count[ch] = 1
print(count)

# using get method
letter = "banana"
count2 = {}
for ch in letter:
    count2[ch] = count2.get(ch, 0) + 1
print(count2)


# random input "mississippi", expected output {'m': 1, 'i': 4, 's': 4, 'p': 2}
sample = "mississippi"
empty_map = {}
for ch in sample:
    empty_map[ch] = empty_map.get(ch, 0) + 1
print(empty_map)

print("----------find most reptetive characters in string")
# find most reptetive characters in string
data = "banana"
char_count = {}
for ch in data:
    char_count[ch] = char_count.get(ch, 0) + 1
print(char_count)

maximum_value = 0
corresponding_key = None
for key, value in char_count.items():
    print(key, value)
    if value > maximum_value:
        maximum_value = value
        corresponding_key = key
print(corresponding_key, maximum_value)

######################
# Kafka-style word count: events = "NEW SETTLE NEW NEW SETTLE CANCEL" Excpected : {"NEW": 3, "SETTLE": 2, "CANCEL": 1}
Events = "NEW SETTLE NEW NEW SETTLE CANCEL"
event_in_list = Events.split()
count_of_event = {}
for event in event_in_list:
    count_of_event[event] = count_of_event.get(event, 0) + 1
print(count_of_event)



    