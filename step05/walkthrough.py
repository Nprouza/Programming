def letter_grade(score):
    """
    Purpose: turn number score into a letter grade
    Paraments: score(int) _ the score from 0 to 100
    retunrs: the letter grade (str)
    """
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    else:
        return 'F'

for score in [50, 73, 81, 79, 64]:
    print(f'{score}: {letter_grade(score)}')