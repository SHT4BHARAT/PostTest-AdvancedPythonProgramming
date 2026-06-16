s={"Shivansh","Vikram","Sohit","Shivam","Shivansh","Sohit"}
print(s)

s.add("Shivanshu")
s.add("Rahul")
print(s)

d={"Shivanshu":76,"Vikram":96,"Rohit":55,"Sohit":65}

for a in d.values():
    if a>=75:
        print("Pass with Distinction")

    elif a>=60:
            print("Pass the exam")

    else:
        print("fail the exam")