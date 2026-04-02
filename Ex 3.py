total_score = 0
student = 0
with open("C:/Users/Hieu/Downloads/testfile.txt", "r") as file:
    for line in file:
        line = line.strip()
        if line:            
            part = line.split(",")
            student += 1
            score = int(part[1])
            total_score += score
print(f"The total score of all students is: {total_score}")
print(f"The Number of students is: {student}")