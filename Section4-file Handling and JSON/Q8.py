import os

f=open("employees.txt","w")
f.write("Shivansh  85000")
f.write("\nShivanshu  80000")
f.write("\nShivam  88000")
f.write("\nShivalik  87000")
f.close()


f=open("employees.txt","r")
constant=f.read()
print(constant)
f.close()

f=open("employees.txt","a")
f.write("\n Shreya  100000")
f.write("\n Shreyash  105000")
f.close()
print("New data added")

f=open("employees.txt","r")
constant=f.read()
print(constant)
f.close()

if os.path.exists("employees.txt"):
    print("The file exists!")
else:
    print("The file does not exist.")
    


