students = (
    (101, "Aarav", 15, (88, 92, 79)),
    (102, "Riya", 16, (90, 85, 88)),
    (103, "Kabir", 15, (76, 80, 72)),
    (104, "Ananya", 17, (95, 98, 94))    
)

print(f"Name: {students[1][1]}, English Score: {students[1][3][2]}")
print(students[3][3][0])

def average_score(students):
    global average
    average = 0
    new = []
    for i in range(len(students)):
        average = round((sum(students[i][3]))/3)
        if average > 85:
            new.append(students[i][1])
        print(f"Average score of {students[i][1]} is: {average}")

    print(f"Students with average score greater than 85: {new}")

average_score(students)