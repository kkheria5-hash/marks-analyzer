def calculate_grade(percentage):
    """Return a letter grade based on percentage."""
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


def calculate_result(percentage):
    """Return Pass or Fail based on percentage."""
    return "Pass" if percentage >= 40 else "Fail"