# Problem: first time it bypasses the checking with method
class User:

    def __init__(self, email):
        print("INIT → saving _email into instance")
        self._email = email

    # getter
    @property
    def email(self):
        print("GETTER METHOD EXECUTED")
        return self._email

    # setter
    @email.setter
    def email(self, value):
        print("SETTER METHOD EXECUTED")
        self._email = value


# @property
# def email(...) === email = property(getter, setter)
# email → property object

# u = User("abc@gmail.com")
# 1. __init__ runs
# 2. _email stored in instance dictionary
# 3. Internally: u.__dict__ = {   '_email': 'abc@gmail.com'}
# 4. u.email user runs
# 5. Check instance first: Does u.__dict__ contain "email" ? (No)
#    Because only _email exists.
# 6. Check class: Does User class contain "email" ? (YES)
#    Finds: email → property object
# 7. Special rule: Python sees Oh! this is a property (descriptor)
#    So instead of returning it directly:
#    call its getter automatically
# 8.GETTER METHOD EXECUTED



u = User("abc@gmail.com")

print("\nReading email:")
print(u.email)

print("\nSetting email:")
u.email = "new@gmail.com"

print("\nReading again:")
print(u.email)


# Now if email is private
# chain remains same just name mangles
# 1. Check instance: u.__dict__ → 'email' NOT FOUND
# 2. Check class: User.__dict__ → 'email' FOUND → property object
# 3. Property triggers __get__() → calls getter
# 4. Getter accesses self.__email → Python converts __email to _User__email
# 5. Returns value




# What is property object?
# It is a descriptor. Descriptor controls: attribute access behavior

# We store the actual data in a hidden attribute (like _email), then create a property named email that controls access to that hidden attribute. The property itself does not store or change the value — it simply intercepts reads and writes and calls the getter or setter, which then decides how to access or modify the hidden data.



class User:
    def __init__(self, email):
        self.email = email  # triggers setter

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, value):
        if "@" not in value:
            raise ValueError("Invalid email")
        self.__email = value

# ✅ Why this is good / standard
# 1.	Private storage (__email)
#     The double underscore triggers name mangling, so outside code cannot accidentally overwrite the value.
#     Internal storage is safe: user.__email is inaccessible from outside.
# 2.	Property email as interface
#     All external reads/writes go through the getter/setter.
#     Validation logic is centralized in the setter → avoids code duplication.
# 3.	Setter called in __init__
#     Ensures initial value is validated → consistent with future assignments.
# 4.	Encapsulation
#     Users of User class do not know about __email.
#     You can later change storage logic without breaking external code.




# email = email.setter(fset)
# Getter is required first
# This creates a property object and assigns it to email in the class.
# Setter can only attach to an existing property


# 1️⃣ What is a Descriptor in Python

# A descriptor is a class that defines at least one of these special methods:

# __get__(self, instance, owner)   # read
# __set__(self, instance, value)   # write
# __delete__(self, instance)       # delete


# Any object that implements any of these is a descriptor.

# Descriptors control how attributes are accessed, modified, or deleted.

# 1.1 Why descriptors exist

# Python wants attributes to be more than simple values

# It allows “methods disguised as attributes” (like @property)

# Many built-in Python features use descriptors: