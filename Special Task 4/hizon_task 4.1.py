def write():
    file = open("database.txt", "w")
    file.write(name + "\n")
    file.write(age + "\n")
    file.write(address + "\n")
    file.write(school + "\n")
    file.write(course + "\n")
    file.close()

def read():
    file = open("database.txt", "r")
    content = file.read()
    print(content)

name = str(input("Enter Name: "))
age = str(input("Enter Age: "))
address = str(input("Enter Address: "))
school = str(input("Enter School: "))
course = str(input("Enter Course: "))

write()
print()
read()