from abc import ABC, abstractmethod


# ---------------------------
# Abstraction (Base Contract)
# ---------------------------
class User(ABC):
    portal_name = "VGEC Student Portal"   # class variable

    def __init__(self, user_id, name, email):
        self._user_id = user_id
        self._name = name
        self._email = email
        self.__password = None   # private (encapsulation)

    # ---------------------------
    # Getter & Setter
    # ---------------------------
    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, new_email):
        if "@" not in new_email:
            raise ValueError("Invalid email")
        self._email = new_email

    def set_password(self, pwd):
        if len(pwd) < 6:
            raise ValueError("Weak password")
        self.__password = pwd

    def verify_password(self, pwd):
        return self.__password == pwd

    # abstraction
    @abstractmethod
    def dashboard(self):
        pass

    # static method
    @staticmethod
    def portal_info():
        print("Welcome to Student Management System")

    # class method
    @classmethod
    def change_portal_name(cls, new_name):
        cls.portal_name = new_name


# ---------------------------
# Composition (Course object)
# ---------------------------
class Course:
    def __init__(self, code, title):
        self.code = code
        self.title = title


# ---------------------------
# Student (Inheritance)
# ---------------------------
class Student(User):

    def __init__(self, user_id, name, email):
        super().__init__(user_id, name, email)
        self.courses = []      # composition
        self.grades = {}

    def enroll(self, course):
        self.courses.append(course)

    def view_grades(self):
        return self.grades

    # Polymorphism (override)
    def dashboard(self):
        return f"Student Dashboard: {self._name}"


# ---------------------------
# Teacher
# ---------------------------
class Teacher(User):

    def assign_grade(self, student, course, grade):
        student.grades[course.code] = grade

    def dashboard(self):
        return f"Teacher Dashboard: {self._name}"


# ---------------------------
# Admin
# ---------------------------
class Admin(User):

    def remove_user(self, user):
        print(f"Removed {user._name}")

    def dashboard(self):
        return f"Admin Dashboard: {self._name}"

m=Student(2, "ddfdfUlka", "effsa@b.com")
Student.__init__(m,1,"sdfs","sfds")
s = Student.__new__(Student)   # create empty object
Student.__init__(s, 1, "Ulka", "a@b.com")  # manually init
print(s._name)
Student.__init__(s, 1, "UlkaPatel", "a@b.com")  # manually init
print(s._name)



s.portal_info()
print(s.portal_name)
s.change_portal_name("vgec")
print(s.portal_name)