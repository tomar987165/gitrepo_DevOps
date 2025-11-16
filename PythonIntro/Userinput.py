data=input("Enter any value")

if data.isdigit():
    print("It is a Number")
    print(type(data))
    num=int(data)
    print(num,"datatype: ",type(num))
else:
    print("It is not a number")
