def split_bill(total, people, tip_percent=10):
  tip = total * tip_percent / 100
  final_bill = (total + tip) / people
  return final_bill 

print(round((split_bill(2500,3, 0)),2))
   