def letter_grade(score):
    if score < 0 or score > 100:
        return "Invalid."
    else:
        if score >= 97:
            return "A+"
        if score >= 90:
            return "A"
        if score >= 80:
            return "B"
        if score >= 70:
            return "C"
        if score >= 60:
            return "D"
        if score >= 50:
            return "E"
        else:
            return "F"
for number in [99, 90, 85.5, 72, 60, 59.9 , -5, 101]:
    print(repr(number), "->", letter_grade(number))
