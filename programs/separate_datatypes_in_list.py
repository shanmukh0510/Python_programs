def separate_datatypes_in_list():
    list = [1, 2, 3, "shan", "sha", "sh"]
    nums = []
    strings = []
    for i in list:
        if type(i) == int:
            nums.append(i)
        else:
            strings.append(i)
    print(nums)
    print(strings)
separate_datatypes_in_list()

