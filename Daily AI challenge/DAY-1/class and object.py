class student:
    def __init__(self,name,roll_number,department):
        self.name=name
        self.roll_number=roll_number
        self.department=department
    def display_details(self):
        print("Name:",self.name)
        print("Roll number:",self.roll_number)
        print("Department:",self.department)
student1=student("Deku",101,"AI & DS")
student2=student("Alex",102,"CSE")
print("student 1")
student1.display_details()
print("\nstudent 2")
student2.display_details()