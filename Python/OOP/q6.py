class Temperature:
  def __init__(self, celsius):
    self.celsius = celsius
  def get_celsius(self):
    return self.celsius
  def set_celsius(self, value):
    if value < -273.15:
      return "Below absolute zero is not possible"
    else:
      self.celsius = value
  def to_fahrenheit(self):
    return self.celsius * 9/5 + 32

temp = Temperature(34)
print(temp.get_celsius())
print(temp.set_celsius(-300))
print(temp.to_fahrenheit(100))
