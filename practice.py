print(7//2)
print(-7/2)
print(-7//2)
print(-7%2)

print("#####################")
print(9%4) #1
print(-9//4) #-3
print(-9%4) # 4*(-3)+rem=-9 > remainder = 3
print(-8%3) # 3*(-3)+remainder=-8 > -8+9 = 1

############################## check string is palindrome or not
def is_palindrome(text):
    text = text.lower()
    if text == text[::-1]:
        return True
    else:
        return False

print(is_palindrome("A man, a plan, a canal: Panama"))