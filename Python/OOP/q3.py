class Student:
  def __init__(self, name, *marks):
    self.name = name
    self.marks = marks
  def average(self):
    return sum(self.marks) / len(self.marks)
  def grade(self):
    avg = self.average()
    if avg >= 80:
      return "A"
    elif avg >= 70:
      return "B"
    elif avg >= 60:
      return "C"
    else:
      return "F"
  def report(self):
    return f"Name: {self.name}, Average: {self.average()}, Grade: {self.grade()}"
std1 = Student("Amna", 85, 90, 78)
std2 = Student("Faisal", 65, 70, 72)
print(std1.report())
print(std2.report())