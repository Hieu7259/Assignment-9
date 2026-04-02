def keyword_infile(findkeyword):
    linecount = 0
    results = []

    with open("C:/Users/Hieu/Downloads/mbox-short.txt", "r") as file:
        for line in file:
            linecount += 1
            if findkeyword in line:
                results.append(linecount)
    return results  
demand_keyword = input("Enter a keyword: ")
print(keyword_infile(demand_keyword))