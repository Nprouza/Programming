temps = [61, 58, 67, 72, 64, 59, 70]
lowest_temp = 0

for i in range(len(temps)):
    if temps[i] < temps[lowest_temp]:
        lowest_temp = i

print(f"Lowest: {temps[lowest_temp]} on day {lowest_temp + 1}")