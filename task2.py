class Person:
    pass

class Student(Person):
    pass

class GroupLeader(Student):
    pass

person = Person()
student = Student()
leader = GroupLeader()

print("Таблиця isinstance():")
print(f"{'Об’єкт':<15} {'Person':<10} {'Student':<10} {'GroupLeader':<12}")
print("-" * 50)

for name, obj in [
    ("person", person),
    ("student", student),
    ("leader", leader)
]:
    print(
        f"{name:<15} "
        f"{str(isinstance(obj, Person)):<10} "
        f"{str(isinstance(obj, Student)):<10} "
        f"{str(isinstance(obj, GroupLeader)):<12}"
    )

print("\nТаблиця issubclass():")
print(f"{'Клас':<15} {'Person':<10} {'Student':<10} {'GroupLeader':<12}")
print("-" * 50)

for name, cls in [
    ("Person", Person),
    ("Student", Student),
    ("GroupLeader", GroupLeader)
]:
    print(
        f"{name:<15} "
        f"{str(issubclass(cls, Person)):<10} "
        f"{str(issubclass(cls, Student)):<10} "
        f"{str(issubclass(cls, GroupLeader)):<12}"
    )

print("\nПорядок пошуку методів GroupLeader:")
print(GroupLeader.__mro__)