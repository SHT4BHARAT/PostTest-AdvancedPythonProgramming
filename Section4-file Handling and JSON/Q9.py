import json
students_data = [
    {"name": "Shivanshu", "age": 22, "city": "Bhopal", "course": "CSIT", "marks": 85},
    {"name": "Santosh", "age": 21, "city": "Raipur", "course": "CSE", "marks": 65},
    {"name": "Shivanh", "age": 19, "city": "Gorakhpur", "course": "AI/ML", "marks": 92},
    {"name": "Jigar", "age": 20, "city": "Patna", "course": "CSCY", "marks": 70}
]

with open('students.json', 'w') as file:
    json.dump(students_data, file, indent=4)

with open('students.json', 'r') as file:
    loaded_students = json.load(file)

print("Students with marks > 70:")
for student in loaded_students:
    if student['marks'] > 70:
        print(f"- {student['name']}: {student['marks']} marks")

print(f"\nTotal number of students: {len(loaded_students)}")
