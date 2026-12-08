class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def calculate_grade(self):
        if self.marks < 0 or self.marks > 100:
            return "Invalid Marks"
        elif self.marks >= 90:
            return "A"
        elif self.marks >= 75:
            return "B"
        elif self.marks >= 50:
            return "C"
        else:
            return "Needs Improvement"


# Store students in a list
students = [
    Student("John", 95),
    Student("Alice", 80),
    Student("Bob", 65),
    Student("Tom", 40),
    Student("Sam", 120)  # Invalid marks
]

# Display results
for student in students:
    print("Name:", student.name)
    print("Marks:", student.marks)
    print("Grade:", student.calculate_grade())
    print("-------------------")