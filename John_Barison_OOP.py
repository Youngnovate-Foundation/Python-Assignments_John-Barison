class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.__grade = grade 
    def get_grade(self):
        return self.__grade
    
    def set_grade(self, grade):
        self.__grade = grade
        
    def display_info(self):
        print("\nDisplaying student info:")
        print(f"Student's name : {self.name}.")
        print("Student's age : {self.age}")
        print("Student's grade : {self.__grade}.")
    
class GraduateStudent(Student):
    def __init__(self, name, age, grade, degree):
        super().__init__(name, age, grade)
        self.degree = degree
        
    def display_info(self):
        super().display_info()
        print(f"Student's Degree : {self.degree}")
        
   
student1 = Student("John", 20, "A+")
student2 = Student("Barison", 21, "B")
grad_student = GraduateStudent("David", 25, "A", "Computer Engineering")

student1.display_info()
student2.display_info()
grad_student.display_info()