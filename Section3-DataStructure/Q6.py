l=["Bhopal","Delhi","Mumbai","Jaipur","Kolkata","Gandhinagar","Chandigarh","Raipur"]
print("First four city as follows")
for i in range(4):
    print(l[i])

print("Last four city as follows")
for i in range(4,8):
    print(l[i])

l.append("Chennai")

l.remove("Bhopal")

print(l)
t=tuple(l)

print(t)
    



