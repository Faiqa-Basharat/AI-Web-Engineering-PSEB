class Student:
  count = 0
  def __init__(self, name):
    self.name = name
    Student.count += 1
std1 = Student("Amna")
std2 = Student("Faisal")
std3 = Student("Ali")
print(f"Total students: {Student.count}")
print(std1.name)
print(std2.name)
print(std3.name)