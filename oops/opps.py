"""
=============================
PYTHON OOPS – PRACTICE NOTES
=============================
"""


# =====================================
# 1️⃣ Class, Object, Attributes, Methods
# =====================================

class Student:
    college = "VGEC"        # class attribute (shared)

    def set_data(self, name, marks):   # instance method
        self.name = name              # instance attribute
        self.marks = marks

    def study(self):
        print("Studying...")


s1 = Student()
s1.set_data("Ulka", 95)

print(s1.name)
print(s1.college)



# =====================================
# 2️⃣ Constructor (__init__)
# =====================================

class Student:

    def __init__(self, name, marks):   # constructor
        self.name = name
        self.marks = marks

    def show(self):
        print(self.name, self.marks)


s2 = Student("Riya", 88)
s2.show()



# =====================================
# 3️⃣ Encapsulation (Private variable)
# =====================================

class Student:

    def __init__(self, marks):
        self.__marks = marks     # private

    def show(self):
        print(self.__marks)


s3 = Student(80)
s3.show()



# =====================================
# 4️⃣ Getter / Setter using @property
# =====================================

class Student:

    def __init__(self, marks):
        self.__marks = marks

    @property
    def marks(self):          # getter
        return self.__marks

    @marks.setter
    def marks(self, value):   # setter
        if value >= 0:
            self.__marks = value


s4 = Student(70)

print(s4.marks)   # calls getter

s4.marks = 95     # calls setter

print(s4.marks)



# =====================================
# 5️⃣ Static Method
# =====================================

class Student:

    @staticmethod
    def college():
        print("VGEC")


Student.college()



# =====================================
# 6️⃣ Inheritance (Single)
# =====================================

class Car:
    def start(self):
        print("Car starting...")


class Toyota(Car):
    def music(self):
        print("Music playing...")


t1 = Toyota()

t1.start()   # inherited
t1.music()



# =====================================
# 7️⃣ super()
# =====================================

class Car:

    def __init__(self, type):
        self.type = type


class Toyota(Car):

    def __init__(self, type):
        super().__init__(type)   # call parent constructor


t2 = Toyota("Electric")
print(t2.type)



# =====================================
# 8️⃣ Polymorphism (Method overriding)
# =====================================

class Animal:
    def sound(self):
        print("Some sound")


class Dog(Animal):
    def sound(self):
        print("Bark")


class Cat(Animal):
    def sound(self):
        print("Meow")


animals = [Dog(), Cat()]

for a in animals:
    a.sound()    # different behavior



# =====================================
# 9️⃣ Class Method
# =====================================

class Student:

    school = "ABC School"

    @classmethod
    def change_school(cls, name):
        cls.school = name


Student.change_school("XYZ School")

print(Student.school)



# =====================================
# 🔟 Magic Method (__str__)
# =====================================

class Student:

    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"Student({self.name})"


s5 = Student("Ulka")
print(s5)   # calls __str__



# =====================================
# 1️⃣1️⃣ Delete Object
# =====================================

s6 = Student("Temp")
del s6   # delete reference
