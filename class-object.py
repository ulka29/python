# Class & Object (Foundation)
class user:
    pass
u1=user()
print(u1)
# __init__ Constructor
# Runs automatically when object is created
# Refers to current object

class User:
    platform="web"                 # class variable
    def __init__(self, name, age): 
        self.name = name           #Instance variable
        self.age = age
u1=User("ulka",23)
print(User.platform)
print(u1.platform)
print(u1.name)

# Instance vs Class Variables
# Class variable → config, constants
# Instance variable → user-specific data
