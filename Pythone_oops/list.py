my_list=[1,2,3,4,5,6,7,8]
print(my_list)
print("Element at the indedx 1:", my_list[1])
my_list.append(9) #add a new item
my_list[2]=33 #update item
print("After update:", my_list)
my_list.insert(0,20)
print("After insertion: ", my_list)
my_list.pop() #remove last element
my_list.pop(3) #remove element from index3
print("after removal: ", my_list)
length= len(my_list)
print("Lenght of mylist: ",length)