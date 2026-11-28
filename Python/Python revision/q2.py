def format_name(name):
  words = name.strip().split()
  full__name= " ".join(words).title()
  initials = " "
  for word in words:
    initials += word[0].upper() + "."
  return full__name, initials
print(format_name("Sana   fatima  "))