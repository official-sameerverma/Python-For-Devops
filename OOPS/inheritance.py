class Person:

    def __init__(self, name, age):
        self.name=name
        self.age=age
    
    def show_details(self):
        print("Name : ", self.name)
        print("Age : ", self.age)


class Student(Person):

    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id=student_id
    
    def show_details(self):
        super().show_details()
        print("STUDENT_ID : ", self.student_id)
    
    def study(self):
        print("Study is going on!!")

class Employee(Person):

    def __init__(self, name, age, emp_id, salary):
        super().__init__(name, age)
        self.emp_id=emp_id
        self.salary=salary
    
    def show_details(self):
        print("-----------------------------------------------------")
        super().show_details()
        print("EMPID : ", self.emp_id)
        print("SALARY : ", self.salary)

    def salaries(self):
        print("YOU ARE ELIGIBLE TO SALARY")
    
    


s1=Student("SAM", 24,8)
s1.show_details()
s1.study()

e1=Employee("Ruma", 25, "ppil109", 45000)
e1.show_details()
e1.salaries()
        