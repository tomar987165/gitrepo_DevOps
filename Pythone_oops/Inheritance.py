class person:
    def __init__(self, name, age):
        self.name=name
        self.age=age
    def show_details(self):
        print("------------------------------------")
        print(f"Name : {name}")
        print(f"age : {age}")
#studnet is the child of person class
#Parent name always omes afer child name
class Student(person):
    def __init__(self, name, age, student_Id):
        super().__init__(name, age)
        self.student_Id=student_Id
    def show_details(self):
        print(f"Student id is: {self.student_Id}")
    def study():
        print("Study going one")
s1= Student("Manish",26,"S101")
s1.show_details
s1.study
