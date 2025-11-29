print("Name: Jed L. Hizon")
print("School: FEU TECH")
print("Machine Problem - 2")
original_list = [18, 19, 20]
print(f"Original list: {original_list}")

for i in range (6):
    match i:
        case 0: # option a
            original_list[1] = 17
            print(f"(a) {original_list}")

        case 1: # option b
            tuple_number = (4, 5, 6)
            original_list.extend(tuple_number)
            print(f"(b) {original_list}")

        case 2: # option c
            original_list.pop(1)
            print(f"(c) {original_list}")
        
        case 3: # option d
            original_list.sort()
            print(f"(d) {original_list}")
        
        case 4: # option e
            original_list.extend(original_list)
            print(f"(e) {original_list}")
        
        case 5: # option f
            original_list[3] = 25
            print(f"(f) {original_list}")