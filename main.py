class Student:
    def __init__(self, name, surname, age, grades=None):
        self.name = name
        self.surname = surname
        self.age = age
        if grades is None:
            self.grades = {}
        else:
            self.grades = grades

    def add_grade(self, subject, grade):
        self.grades[subject] = grade

    def get_average_grade(self):
        if not self.grades:
            return 0
        return sum(self.grades.values()) / len(self.grades)

    def get_grades(self):
        return self.grades

    def __str__(self):
        return f"Name: {self.name}, Surname: {self.surname}, Age: {self.age}"

class GradeBook:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def get_student(self, name, surname):
        for student in self.students:
            if student.name == name and student.surname == surname:
                return student
        return None

    def get_all_students(self):
        return self.students

def main():
    grade_book = GradeBook()
    while True:
        print("1. Add student")
        print("2. Add grade")
        print("3. Get student info")
        print("4. Get all students")
        print("5. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            name = input("Enter student name: ")
            surname = input("Enter student surname: ")
            age = int(input("Enter student age: "))
            student = Student(name, surname, age)
            grade_book.add_student(student)
        elif choice == "2":
            name = input("Enter student name: ")
            surname = input("Enter student surname: ")
            student = grade_book.get_student(name, surname)
            if student:
                subject = input("Enter subject: ")
                grade = float(input("Enter grade: "))
                student.add_grade(subject, grade)
            else:
                print("Student not found")
        elif choice == "3":
            name = input("Enter student name: ")
            surname = input("Enter student surname: ")
            student = grade_book.get_student(name, surname)
            if student:
                print(student)
                print("Grades:")
                for subject, grade in student.get_grades().items():
                    print(f"{subject}: {grade}")
                print(f"Average grade: {student.get_average_grade()}")
            else:
                print("Student not found")
        elif choice == "4":
            for student in grade_book.get_all_students():
                print(student)
                print("Grades:")
                for subject, grade in student.get_grades().items():
                    print(f"{subject}: {grade}")
                print(f"Average grade: {student.get_average_grade()}")
                print()
        elif choice == "5":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()