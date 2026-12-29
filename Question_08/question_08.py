def move_zeroes(nums):
    zeros = nums.count(0)
    for i in range(zeros):
        nums.remove(0)    # take one zero out
        nums.append(0)    # and put it at the end


nums = [0, 1, 0, 3, 12]
move_zeroes(nums)
print(nums)
