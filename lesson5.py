#Function to reverse a string

def reverse_str(a):
    return a[::-1]
print(reverse_str("Rahul"))

#word info
def word_info(a):
    return len(a.split()),a.split()[-1]
print(word_info("Hi My name is Rahul"))

#make tag
def make_tag(a,b="_"):
   list = a.split()
   return b.join(list)

print(make_tag(" big data "))
print(make_tag("big data","-"))
print(make_tag("I love   big data"))