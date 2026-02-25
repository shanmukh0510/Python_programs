def largest_number():
    nums = [10, 20, 4, 45, 99]
    max_num = nums[0]
    for i in range(0,len(nums)):
        if nums[i] > max_num:
            max_num = nums[i]
    print(max_num)
largest_number()
