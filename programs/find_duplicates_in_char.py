def find_duplicates_in_char():
    char = "shanmukharao maradana"
    ch = []
    duplicates = []
    for i in char:
        if i not in ch:
            ch.append(i)
        else:
            duplicates.append(i)
    print(ch)
    print(set(duplicates))
find_duplicates_in_char()