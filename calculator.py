def calculate_grade(marks):
    if marks < 0 or marks > 100:
        raise ValueError("Invalid marks")

    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"
