#Why set is perfect for deduplication

# A set is implemented as a hash table, just like dict.
# If hash already exists → duplicate → ignore
# If hash doesn’t exist → insert
visited_users = set()
visited_users.add("user_123")
visited_users.add("user_123")
visited_users.add("user_456")


#Result:

{"user_123", "user_456"}


#No extra code.
#No if.
#No loops.


# 1. API Rate Limiting

# Problem:
# One user spams API requests.

# /user/profile
# /user/profile
# /user/profile
# Solution:

active_users = set()
user_id=235334
if user_id in active_users:
    block_request()
else:
    active_users.add(user_id)




li=["apple","orange",10,20]
for i in li:
    if(i=="apple"):
        print("succes")
else:
    print("Failure")

#else runs if loop finishes without break
#for avoid using flags
#for uses iterator internally
#Backend Use: Processing DB results, Iterating API data, Validation loops
dict={"fruite":"apple"}
for key in dict:
    print(key,dict[key])

# *args
# “Accept any number of positional arguments”
# Internally: args == (1, 2, 3, 4, 5) 👉 args is a tuple
# When to use *args
# Number of inputs is unknown
# Inputs are similar in meaning
def average(*marks):
    return sum(marks) / len(marks)


# **kwargs
# “Accept any number of keyword (named) arguments”
# kwargs is a dictionary

# Configuration passing: Internally handled as **kwargs.

#connect_db(host="localhost", port=5432, timeout=10)


# API request data (Flask / FastAPI)
def create_user(**request_data):
    validate(**request_data)


#Order rules (IMPORTANT)
def func(a, b, *args, c=10, **kwargs):
    pass
#def func(**kwargs, *args):   # SyntaxError

func(1, 2)
# How Python unpacks:
# a       = 1
# b       = 2
# args    = ()
# c       = 10   # default
# kwargs  = {}
func(1, 2, 3, 4, c=50, x=7, y=8)
# a       = 1
# b       = 2
# args    = (3, 4)
# c       = 50
# kwargs  = {'x': 7, 'y': 8}




# 3️⃣ Where lambda is actually useful (REAL cases)
# 🔹 1. Sorting data (MOST COMMON)
# Example: sort users by age

users = [
    {"name": "A", "age": 25},
    {"name": "B", "age": 20},
    {"name": "C", "age": 30},
]

users.sort(key=lambda u: u["age"])
print(users)
# Internally (simplified mental model):

# (25, user_A)
# (20, user_B)
# (30, user_C)


# Without lambda (overkill)
# def get_age(u):
#     return u["age"]

# users.sort(key=get_age)


# 🔹 2. map, filter, reduce
# Map (transform)
prices = [100, 200, 300]
with_tax = list(map(lambda p: p * 1.18, prices))

# 🔹 3. Backend validation (small rules)
validators = {
    "email": lambda x: "@" in x,
    "age": lambda x: x >= 18
}



# Function Annotations (Type Hints) doesn work directly
def add(a: int, b: int) -> int:
    return a + b
print(add(3,4))
print(add(3.5,4))

# ✔ Improves readability
# ✔ Used by FastAPI, linters
