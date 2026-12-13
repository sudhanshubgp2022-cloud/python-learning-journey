def main():
    marks = get_marks()

    total = calculate_total(marks)
    average = total / len(marks)
    highest = find_highest(marks)
    lowest = find_lowest(marks)

    print(f"Marks : {marks}")
    print(f"Total : {total} / 500")
    print(f"Average : {average: .2f}")
    print(f"Highest : {highest}")
    print(f"Lowest : {lowest}")

def get_marks():
    marks = []
    for i in range(5):
        mark = int(input(f"Enter marks of subject {i + 1} : "))
        marks.append(mark)

    return marks

def calculate_total(marks):
    total = 0
    for mark in marks:
        total += mark
    return total

def find_highest(marks):
    highest = marks[0]
    for mark in marks:
        if mark > highest:
            highest = mark
    return highest

def find_lowest(marks):
    lowest = marks[0]
    for mark in marks:
        if mark < lowest:
            lowest = mark
    return lowest

main()