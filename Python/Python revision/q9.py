def valid_num(number):
  if (len(number) == 12
    and number.startswith("03")
    and number[4] == "-"
    and number[:4].isdigit()
    and number[5:].isdigit()):
   return True
  else:
    return False
number = input("Enter Number: ")
print(valid_num(number))