with open("C:/Users/Hieu/Downloads/mbox-short.txt", "r") as file:
    linecount = 0
    for line in file:
        if line.strip():
            linecount += 1
    print(linecount)
