def class_report (record):
  marks = []
  topper = " "
  highest = 0
  below60 = []
  for name , mark in record:
    marks.append(mark)
    if mark > highest:
      topper = name
      highest = mark
    else:
     if mark < 60:
      below60.append(name)
  average = round(sum(marks) / len(marks),2)
             
  return average, topper, below60
record = [("Ali", 85), ("Sara", 92), ("Ahmed", 58)]
print(class_report(record))
