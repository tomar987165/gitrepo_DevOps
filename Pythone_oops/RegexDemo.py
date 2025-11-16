import re

text = "hello world"

#check start with then Match
pattern=r"hello"
match = re.match(pattern,text)
if match:
    print("text is starting with hello")
else:
    print("test is not starting with hello")

#Check in entire sting or text use Search
Search= re.search(r"world", text)
if Search:
    print('Text has the "world" word')
else:
    pring('text does not has the "world" word')


