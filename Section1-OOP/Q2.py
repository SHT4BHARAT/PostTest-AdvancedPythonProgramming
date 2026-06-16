class Person:
    def __init__(self):
        pass

    def walk(self):
        print("Person Can Walk")

    def talk(self):
        print("Person Can Talk")

class Teacher(Person):
    def __init__(self):
        pass

    def teach(self):
        print("Teacher can Teach")

class Student(Person):
    def __init__(self):
        pass

    def study(self):
        print("Teacher can Study")

t=Teacher()
t.walk()
t.talk()
t.teach()

s=Student()
s.walk()
s.talk()
s.study()
