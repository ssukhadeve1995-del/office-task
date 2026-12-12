


d1={
    "a":1,
    "b":2,
    "c":3,
    "d":4
}
print(d1)
print(len(d1))
print(d1.keys())
print(d1.values)
print(d1.items())


student={
    "e":60,
    "f":70,
    "g":20,
    "h":10
}

print(len(student))
max_key=max(student,key=student.get)
print("Key with maximum value:",max_key)
print("maximum value:",student[max_key])
total=sum(student.values())
print(total)

average=total/len(student)
print(average)

grouped={}

for item,category in student.items():
    if category not in  grouped:
        grouped[category]=[]
        grouped[category].append(student)
        print(grouped)

d2={**d1,**student}
print(d2)