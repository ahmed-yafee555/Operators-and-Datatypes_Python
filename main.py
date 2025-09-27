"""

DType Example Description

int 5, -10, 0 => Whole numbers (positive or negative)

float 3.14, -0.5, 2.0 => Decimal numbers

str "Hello", 'Python' => Text (enclosed in quotes)

bool True, False => Boolean (True/False)

list [1, 2, 3], ["a", "b"] => Ordered, mutable collection

tuple (1, 2, 3), ("a", "b") => Ordered, immutable collection

dict {"name": "Alice", "age": 25} => Key-value pairs

set {1, 2, 3} => Unordered, unique elements

"""

x    = 20
y    = 22.22222
name = "Ahmed Yafee"
isStudent = True

print(f"The value of x = {x} and the datatype of x = {type(x)}")
print(f"The value of x = {y} and the datatype of x = {type(y)}")
print(f"My name = {name} and the datatype of my name = {type(name)}")
print(f"Am I a student = {isStudent} and the datatype of True = {type(isStudent)}")

message = """
My name is Ahmed Yafee . I am in class six . I love to code ^_^
"""

print(message)

compare1 = 'My name is Ahmed Yafee'
compare2 = 'My name is Mohammed Yafee'
compare3 = 'My name is Ahmed Yafee'

print(compare1 == compare2)
print(compare1 == compare3)


        