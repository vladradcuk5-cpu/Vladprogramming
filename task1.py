
class Student:
    college = "FKTBP VNU"
    count = 0

    def __init__(self, name, surname, group, birth_year):
        self.name = name
        self.surname = surname
        self.group = group
        self.birth_year = birth_year
        Student.count += 1

    def full_name(self):
        return f"{self.name} {self.surname}"

    def age(self, year):
        return year - self.birth_year

    def card(self):
        return (
            "+---------------------------+\n"
            f"| {self.full_name():25} |\n"
            f"| group: {self.group:18} |\n"
            f"| age in 2026: {self.age(2026):14} |\n"
            f"| college: {self.college:17} |\n"
            "+---------------------------+"
        )


student1 = Student("Vladyslav", "Radchuk", "IT-32", 2009)
student2 = Student("Ivan", "Petrenko", "IT-32", 2008)

print(student1.card())
print()
print(student2.card())

print("\n--- College ---")
print("Through class:", Student.college)
print("Through object:", student1.college)

student1.college = "Lutsk College"

print("\nAfter changing college:")
print("Student 1:", student1.college)
print("Student 2:", student2.college)
print("Class:", Student.college)

print("\n--- Number of students ---")
print("Student count:", Student.count)

print("\n--- Dictionaries ---")
print("student1.__dict__:", student1.__dict__)
print("Student.__dict__:", Student.__dict__)
