from multiprocessing.reduction import duplicate


def count_occurance():
    name = "shanmukharaomaradana"
    duplicates = {}
    for i in name:
        if i in duplicates:
            duplicates[i] = duplicates[i] + 1
        else:
            duplicates[i] = 1
    print(duplicates)

    for key, value in duplicates.items():
        print(key, value)
    print(40 * "*")

    for key in duplicates:
        print(key)
count_occurance()


