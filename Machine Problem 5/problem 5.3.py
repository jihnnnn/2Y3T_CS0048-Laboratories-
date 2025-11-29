number_list = [30, 7, 30, 2, 88, 44, 60, 40, 1, 53, 100, 72, 86, 64, 40, 85, 3,
               19, 63, 84, 17, 31, 95, 84, 99, 60, 85, 74, 65, 38, 43, 80, 39,
               70,8, 21, 32, 68, 64, 55, 88, 84, 49, 68, 70, 98, 21, 51, 3, 97]

for number in number_list:
    if number > 10:
        x = number_list.index(number)
        number_list[x] = 666

equal = number_list.count(666)
not_equal = len(number_list) - equal
print("Name: Jed L. Hizon")
print("School: FEU TECH")
print("Machine Problem - 3")
print(f"OUTPUT IS: {number_list}")
print(f"Total equal values: {equal}")
print(f"Total not equal values: {not_equal}")
