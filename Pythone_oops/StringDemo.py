#Creating strings

str1="hello"
str2="world"
str3= "----------- this a singly line strings"

print(str3)

greeting=str1+" "+str2
print(greeting)

#repeat string
print((str1+" ")*4)

#string slicing
print(greeting[0:5])
print(greeting[-6:])

#string length

print("Length of greeting is: ", len (greeting))

#upper case and lower case
print(f"Uppercase: {greeting.upper()}")
print(f"Lower: {greeting.lower()}")

#split and join

Statment="My name is manish tomar and i am 32"
words=Statment.split()
print(words)
print("_".join(words))

#check string start with ends with
print("Python".startswith("Py"))
print("Python".endswith("on"))