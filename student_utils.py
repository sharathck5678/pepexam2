def calculate_average(*marks):
    return sum(marks) / len(marks)

def get_grade(avg, pass_mark=40):

    if avg < pass_mark:
        return "F"
    elif avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 55:
        return "C"
    else:
        return "D"