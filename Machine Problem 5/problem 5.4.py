print("Name: Jed L. Hizon")
print("School: FEU TECH")
print("Machine Problem - 4")

alphabet_string = 'abcdefghijklmnopqrstuvwxyz'
alphabet = list(alphabet_string)
length = 0

for letter in alphabet:
    length += 1
    print("'", end="")
    for iteration in range(1, (length+1), 1):
        print(f"{letter}", end="")

    print("'", end=" ")
    