students = {"Ali": 85, "Sara": 92, "Ahmed": 76, "Hina": 58, "Bilal": 64}

for name, marks in students.items():
  if marks >= 80:
    print(f"{name}:A")
  elif marks >= 70:
    print(f"{name}:B")
  elif marks >= 60:
    print(f"{name}:C")
  else:
    print(f"{name}:F")

average = sum(students.values()) / len(students)
print(f"Average is:", average)
 