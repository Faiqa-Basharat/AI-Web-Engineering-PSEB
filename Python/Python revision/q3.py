def count_types(text):
  letters = 0
  digits = 0
  spaces = 0
  others = 0
  for char in text:
    if char.isalpha():
      letters+=1
    elif char.isdigit():
      digits+=1
    elif char.isspace():
      spaces+=1
    else:
      others+=1
  return letters, digits, spaces, others
print(count_types("Pakistan 2026!"))