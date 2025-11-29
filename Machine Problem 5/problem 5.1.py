numbers_list = [63, 52, 10, 42, 32, 17, 60, 45, 47, 39, 
                71, 55, 41, 95, 70, 48, 42, 32, 13, 35]


def print_list():
    print(f"(a) Numbers in the list: [", end="")

    for numbers in numbers_list:
        print(numbers, end=" ")
    
    print("]")

def average():
    avg = sum(numbers_list) / len(numbers_list)
    print(f"(b) The average is: [{avg:.2f}]")

def min_max():
    print(f"(c) The largest value is [{max(numbers_list)}] and the smallest value is [{min(numbers_list)}]")

def second_min_max():
    sorted_list = sorted(numbers_list, reverse=True)
    next_highest = sorted_list[1]

    sorted_list = sorted(numbers_list)
    next_smallest = sorted_list[1]
        
    print(f"(d) The second largest value is [{next_highest}] and the second smallest value is [{next_smallest}]")

def check_parity():
    odd = sum(1 for n in numbers_list if n % 2 != 0)
    even = len(numbers_list) - odd
    print(f"(e) There are [{odd}] Odd Numbers in the list")
    print(f"(f) There are [{even}] Even Numbers in the list")

print_list()
average()
min_max()
second_min_max()
check_parity()