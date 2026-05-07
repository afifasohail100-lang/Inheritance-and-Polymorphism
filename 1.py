class student_data:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def display_info (self):
         print(self.name)
         print(self.marks)
    def check_result(self):
        if self.marks>40:
            print("you have cleared")
        else:
            print("Fail")
Student = student_data("Amina",67)
Student.display_info()
Student.check_result ()           
