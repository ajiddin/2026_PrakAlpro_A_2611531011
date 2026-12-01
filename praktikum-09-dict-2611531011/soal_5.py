n = int(input("banyak setoran: "))

cash = {}

for i in range(n):
    data = input().split()
    name = data[0]
    nominal = int(data[1])

    if name in cash:
        cash[name] += nominal
    else:
        cash[name] = nominal

total = sum(cash.values())
top = max(cash, key=cash.get)

for nama, jumlah in cash.items():
    print(f"{nama}: {jumlah}")

print(f"total cash: {total}")
print(f"Top contributor: {top} ({cash[top]})")