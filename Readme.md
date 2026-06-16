
Section 1 — OOP (10 Marks)

Q1. Create a class BankAccount with: (4 Marks)
• Private variable __balance = 10000
• Method deposit(amount) fi add to balance and print new balance
• Method withdraw(amount) fi if amount > balance print 'Insufficient!', else deduct
• Method get_balance() fi print current balance
Create 2 objects and perform deposit and withdraw operations on both.

Q2. Create an Inheritance program using School System: (3 Marks)
• Class Person fi walk(), talk()
• Class Teacher(Person) fi teach()
• Class Student(Person) fi study()
Create objects of Teacher and Student, call all methods including inherited ones.
Q3. Create Abstract class Payment with: (3 Marks)
• Abstract method pay()
• Abstract method receipt()
Create 2 child classes: GPay and CreditCard — implement both methods.
Create objects and call all methods.


Section 2 — Exception Handling (10 Marks)

Q4. Create a Student Registration System: (5 Marks)
• Create your own exception: InvalidAgeError
• Create your own exception: InvalidMarksError
• Ask user to enter: name, age, marks
• If age < 15 or age > 30 fi raise InvalidAgeError
• If marks < 0 or marks > 100 fi raise InvalidMarksError
• If valid fi print 'Student registered successfully!'
• Handle both exceptions and add finally block.

Q5. Create a File Reader System: (5 Marks)
• Ask user to enter a filename
• Try to open and read the file
• If file not found fi print 'File does not exist!'
• If file is empty fi print 'File is empty!'
• If success fi print total number of lines in file
• Add finally block fi print 'Operation complete!'
Section 3 — Data Structures (10 Marks)

Q6. List & Tuple Operations: (4 Marks)
• Create a list of 8 city names
• Print first 4 cities
• Print last 4 cities
• Add a new city at end
• Remove the first city
• Convert list to tuple and print


Section 4 — File Handling and JSON (10 Marks)
Q8. File Handling — Employee System: (5 Marks)
• Create 'employees.txt' and write 5 employees with salary
• Read and print the file
• Append 2 more employees
• Read and print updated file
• Check if file exists using os.path.exists()
• Delete the file

Q9. JSON — Student Database: (5 Marks)
• Create a list of 4 students:
Each student: name, age, city, course, marks
• Save to 'students.json' with indent=4
• Read the file back
• Print only students with marks > 70
• Print total number of students


Section 5 — API and Web Scraping (10 Marks)
Q10. API Task: (5 Marks)
• Call this API:
https://jsonplaceholder.typicode.com/users
• Check status code == 200 before processing
• Print Name, Email, Phone of ALL users
• Save all user data to 'users.json'
• Print total number of users fetched
• Handle all exceptions properly
Q11. Web Scraping Task: (5 Marks)
• Scrape this website: http://quotes.toscrape.com
• Get all quotes and authors
• Print only quotes by 'Albert Einstein'
• Save ALL quotes to 'quotes.json'
• Print total number of quotes scrape