class Average_Grade:

    @staticmethod
    def average_grade(student):
        total = 0
        for grade in student.grades:
            total += grade
        return total / len(student.grades)

