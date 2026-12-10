def average(numbers):
    total = 0
    for i in numbers:
        total += i
    return total / len(numbers)

quizzes = [8, 9, 8, 9]
tests = [80, 90, 85]

print("Quiz average:", average(quizzes))
print("Test average:", average(tests))