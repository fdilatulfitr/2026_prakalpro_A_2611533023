n = int(input())
contributions = {}

for _ in range(n):
    data = input().split()
    name = data[0]
    amount = int(data[1])
    if name in contributions:
        contributions[name] += amount
    else:
        contributions[name] = amount

total_cash = 0
top_name = ""
top_amount = 0

for name, total in contributions.items():
    print(f"{name}: {total}")
    total_cash += total
    if total > top_amount:
        top_amount = total
        top_name = name

print(f"Total cash: {total_cash}")
print(f"Top contributor: {top_name} ({top_amount})")