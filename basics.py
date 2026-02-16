print("pth")
a=10
print("10", end="")
print("pth")
print("10","hello")
print("10"+"hello")

x="awsome"
def myFunc():
    global x
    x="fantastic"
print(x)

str="ulka"
num=2.8
li=["apple", "banana"]
tup=("apple", "banana")
ran=(range(6))
dict={"fruite":"apple"}
set={"apple", "banana","apple"}
byt=b"hello"
print(set)
print(type(num))
print(int(num))
print(byt)
print(ran)



#✅ Mutable Types :list, dict, set, bytearray, custom class objects (default)
#❌ Immutable Types:int, float, bool, str, tuple, frozenset, bytes

li[0]=10
#tup[0]=10 TypeError
li.append(20)
# li.insert(30) error
li.insert(0,40)
print(li)

x=5
print(id(x))
x=x+1
print(id(x))
y=x
z=6
print(id(x),id(y),id(y))
x=10
print(id(x),id(y))

#Mutable Reference Trap
li2=li
li2.append("Mutable Reference Trap")
print(li2,li)

#mutable argument
def change(li):
    li.append("mutable argument")
change(li)

def change2(x):
    x=x+10
change2(x)
print(li,x)


#x={ [1, 2], [3, 4] }   # list is mutable → not hashable
#x=( [1, 2], [3, 4] ) allowed

x=30
if x<10:
    print("Small Number")

elif (x>10):
    print("Big Number")

else:
    print("Not a num")



status = 400
match status:
    case 200:
        print("OK")
    case "404":
        print("invalid status datatype")
    case 404:
        print("Error")
    case _:
        print("Invalid status")

points=(3,0)
match points:
    case (0,y):
        print("On Y axis")
    case (x,0):
        print("on x axis")

i=0
while i<10:
    i=i+1

#default argument
def div(a,b=1):
    return a/b

#positional argument
ans = div(3,6)
print(ans)
#keyword arguments
ans = div(b=3,a=6)
print(ans)
#
ans = div(6)
print(ans)



#higher order function
def calln(fn):
    return fn() + "World"

def greet():
    return "Hello"


print(calln(greet))


#closure
def outer(x):
    def inner(y):
        return x+y
    return inner

out = outer(5)
print(out(3))


#comprehension
li=[1,2,3,4,5,6]
sqrt=[x*x for x in li if x>3]
print(sqrt)




