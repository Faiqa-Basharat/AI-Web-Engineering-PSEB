marks = [78, 45, 92, 33, 67, 88]
passed_count = 0
for i in marks:
  if i >= 40:
    passed_count +=1
    print(f"{i}:Passed")
  else:
    print(f"{i}:Failed")
print(f"Passed count:{passed_count}")
  