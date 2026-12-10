#在真实项目里,如果调用者还要用原数据,就得先复制一份,这时1号的写法反而更安全。

def runningSum(nums):       #1号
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


"""---------------------------------------------"""
#空间上,可以做到只用 O(1) 的额外空间，最优解会修改传入的原列表
def runningSum(nums):       #2号
    for i in range(1, len(nums)):
        nums[i] += nums[i - 1]
    return nums