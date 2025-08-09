# 👩‍🏫 Base class: Person (shared by both Teacher and Student)
class Person:
    def __init__(self, name, age):
        self.name = name              # Public attribute
        self._age = age               # Protected attribute

    def introduce(self):
        print(f"Hello, I'm {self.name}, and I'm {self._age} years old.")

# 👨‍🏫 Derived class: Teacher
class Teacher(Person):
    def __init__(self, name, age, subject, staff_id):
        super().__init__(name, age)
        self.subject = subject
        self.__staff_id = staff_id    # Private attribute

    def teach(self):
        print(f"{self.name} is teaching {self.subject} to a packed classroom.")

    def get_staff_id(self):
        print(f"Staff ID: {self.__staff_id}")

    def move(self):
        print(f"{self.name} rushes between classes and meetings. 🏃‍♂️")

# 👩‍🎓 Derived class: Student
class Student(Person):
    def __init__(self, name, age, grade, student_id):
        super().__init__(name, age)
        self.grade = grade
        self.__student_id = student_id

    def study(self):
        print(f"{self.name} is studying hard for grade {self.grade} exams.")

    def get_student_id(self):
        print(f"Student ID: {self.__student_id}")

    def move(self):
        print(f"{self.name} navigates crowded hallways to get to class. 🚶‍♀️")

# 🏫 Create instances
teacher1 = Teacher("Mr. Adebayo", 45, "Mathematics", "T-1023")
student1 = Student("Chinedu", 16, "SS2", "S-5567")

# 🧪 Demonstrate behavior
teacher1.introduce()
teacher1.teach()
teacher1.get_staff_id()
teacher1.move()

print()  # Spacer

student1.introduce()
student1.study()
student1.get_student_id()
student1.move()