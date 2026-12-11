class Mobile:
   def __init__(self, brand, model, price):
      self.brand = brand
      self.model = model
      self.price = price
   def show(self):
        print(f"{self.brand} & {self.model} & Rs: {self.price}") 

mobilel1 = Mobile("Samsung", "A15", 45000)
mobilel1.show()
