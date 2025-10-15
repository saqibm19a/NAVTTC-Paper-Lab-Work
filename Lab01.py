class Student:
    def __init__(self, name, scores):
        self.name = name
        self.scores = scores

    def calculate_average(self):
        return sum(self.scores) / len(self.scores)

    def get_grade(self):
        average = self.calculate_average()
        if average>= 90:
            return 'A'
        elif average>= 80:
            return 'B'
        elif average>= 70:
            return 'C'
        else:
            return 'F'

# Demonstration
student1 = Student("Ali", [92, 88, 95])
average = student1.calculate_average()
grade = student1.get_grade()

print("Student Name:", student1.name)
print("Average Score:", round(average, 2))
print("Final Grade:", grade)