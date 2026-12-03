
#printing datatypes of variblaes using type() ------------------------------
age = 27
salary = 105000.5
name = "Rahul"
name2 = 'dhrm'
is_active = True
nothing = None #java ka null, python ka none same hai

print(type(age))
print(type(salary))
print(type(name))
print(type(name2))
print(type(is_active))
print(type(nothing))


###################################### variable datatype can be chnage, same vairable can be used again. In java, its not allowed

x = 10
print(x)
print(type(x))
x = "rahulkasana"
print(x)
print(type(x))


#################################### Maths Operators
a=7
b= 2
print(a+b)
print(a/b) #3.5 in python, / always give in decimal. In Java int will come and it will give 3 only
print(a//b) #floor value, Java wala integer decision
print(a%b)
print(a**b)
b+=1
print(b)


#print tricks -----------------------
name = "rahul"
name2 = "dhrm"
age = 27
print("Name:",name,"Age:",age)
print("Name-",name,"Age-",age)
print(f"Name: {name}, Age:{age}") #f string - mostly used
print(f"My name is = {name}, and My age is = {age}")
print(f"My name is = {name2}, and My age is = {age}")
print("a","b","c",sep="-")
print("hello",end="")
print("World")

# taking input from user ----------
name = input("Enter your name-")
age = input("Enter age") #Input() method always returns str datatype
print(type(age)) # class str
age=  int(age) #converting str to int datatype
print(type(age))
if(age>18):
    print("can do voting")
else:
    print("Under 18")
