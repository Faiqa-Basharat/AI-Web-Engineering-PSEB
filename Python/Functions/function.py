# def username(name):
#   print("Hello, I am", name)
# username("Sana")
  
# celcius to farenhiet
# def celcius_to_farenhiet(celcius):
#   return(celcius*9/5) + 32
# print(celcius_to_farenhiet(24))
# print(celcius_to_farenhiet(32))
# print(celcius_to_farenhiet(19))

# how to use return value
# def get_greetings():
#   return "Hello from the function"
# print(get_greetings())

# PASS statement is used because in python a function caannot be empty so we use it when something is added but not necessary like in an account signup when pfp is not mendatory.The pass statement is often used when developing, allowing you to define the structure first and implement details later.

# def function():
#   pass

# def kids_name(fname):
#   print(fname + " Ruffice")
# kids_name("Emil")
# kids_name("George")
# kids_name("Louise")

# to find square and taking input from user
# def square(n):
#   return n *2
# num = int(input("Enter a number:")) 
# print(square(num))

# multiple arguments
# def name (fname , lname , age):
#  print(f"My name is {fname}{lname} and I am {age}")
# first_name = input("Enter first name:")
# last_name = input("Enter last name:")
# user_age = int(input("Enter age: "))
# name(first_name, last_name, user_age)

#  mixing keyword
# def name (fname , lname , age):
#  print(f"My name is {age} and I am {fname} {lname}")
# first_name = input("Enter first name:")
# last_name = input("Enter last name:")
# user_age = int(input("Enter age: "))
# name(first_name, last_name, user_age)

# with loop
def cart(items):
  for item in items:
    print(item)
my_cart = ["Milk", "Bread", "Flour", "Lentils"]
cart(my_cart)
