temps = [61, 58, 67, 72, 64, 59, 70]
highest = temps[0]

for i in temps:
    if i > highest:
        highest = i

print("Highest:", highest)