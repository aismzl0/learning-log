def runningSum(nums):
    nums_output = []
    for i in range(len(nums)):
        if i == 0:
            nums_output.append(nums[0])
        else:
            nums_output.append(nums[i] + nums_output[i-1])
    return nums_output

if __name__ == "__main__":
    nums_str = input("请输入数字")
    nums_str = nums_str.split(",")
    nums = []
    for j in range(len(nums_str)):
        nums.append(int(nums_str[j]))
    print(runningSum(nums))