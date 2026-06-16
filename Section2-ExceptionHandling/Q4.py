class InvalidAgeError(Exception):
    pass

class InvalidMarksError(Exception):
    pass

class StudentRegistration:
    def __init__(self):
        self.name = ""
        self.age = 0
        self.marks = 0

    def getName(self):
        self.name=input("Enter Your Name:")
    
    def getAge(self):
        self.age=int(input("Enter Your Age:"))
        if self.age < 15 or self.age > 30:
            raise InvalidAgeError("Age must be between 15 and 30.")
        
        
    def getMarks(self):
        self.marks=int(input("Enter Your Marks:"))
        if self.marks < 0 or self.marks > 100:
            raise InvalidMarksError("Marks must be between 0 and 100.")
        
       

try:
    s = StudentRegistration()
    s.getName()
    s.getAge()
    s.getMarks()
    print("Student registered successfully!")
except InvalidAgeError as e:
    print(f"Registration Failed: {e}")
except InvalidMarksError as e:
    print(f"Registration Failed: {e}")
except ValueError:
    print("Registration Failed: Please enter a valid number for age and marks.")