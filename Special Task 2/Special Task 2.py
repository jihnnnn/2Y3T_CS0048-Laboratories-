for i in range (3):
    for j in range(2):
        for k in range(1, 6 - i):
            if j == 0:
                print(k, end=" ")
            else:
                print((k*2), end=" ")
        print()

print("END OF NUMBER LISTING")