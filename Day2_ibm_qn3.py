# duplicate account IDs (bina dict aur bina set ke) - 

account_ids = ["A101", "A102", "A103", "A101", "A104", "A102", "A104", "A105", "A104", "A101", "A101"]

seen_list = []
duplicate_list = []
for each_element in account_ids:
    if each_element in seen_list and each_element not in duplicate_list:
        duplicate_list.append(each_element)
    elif each_element not in seen_list:
        seen_list.append(each_element)
print(f"seen List: {seen_list}")
print(f"duplicate List: {duplicate_list}")
print(" and ".join(duplicate_list))