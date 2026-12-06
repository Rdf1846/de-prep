s= "    Hello World     "
#remove spaces and swap the case
print((s.strip()).swapcase())

#Hello world ke words ko , se jodo. Example : "Hello World" -> "Hello,World"
print("Hello World".replace(" ",","))

#Hello world ka last character nikalo
print("Hello world"[len("Hello world")-1])

#Hello World ka last word nikalo, not character
print(("Hello world"[-1:"Hello wolrd".find(" "):-1])[::-1])
