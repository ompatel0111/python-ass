students = { 'krish':89,
             'om':90,
             'yash':88,
             'dhruv':70
             }
name = input("Enter Student's name: ")

if  name in students:
    print(f"{name}'s marks is {students[name]}")
else:
    print(f"{name} not found")
