def count_denomination(amount):
    denomination = (1000, 500, 100, 50, 20, 1)
    count = {}
    
    for d in denomination:
        if amount >= d:
            count[d] = amount // d
            amount %= d
        else: count[d] = 0

    return count


amount = float(input("Enter amount: "))

result = count_denomination(int(amount))

print("*****MONEY DENOMINATION*****")
print(f"{amount} pesos is equivalent to:")

for d, count in result.items():
    if count >= 0:
        peso_label = "pesos bills" if d > 1 else "pesos"
        if d > 1:
            print(f"({count}) {d} {peso_label}")
        else:
            print(f"({count}) {peso_label}")