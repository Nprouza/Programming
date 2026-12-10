temps = [61, 58, 67, 72, 64, 59, 70]
lowest_idx = 0

for i in range(len(temps)):
    if temps[i] < temps[lowest_idx]:
        lowest_idx = i

print(f"Lowest: {temps[lowest_idx]} on day {lowest_idx + 1}")