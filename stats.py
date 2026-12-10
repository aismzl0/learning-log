def find_max(nums):

    biggest = nums[0]
    for n in nums:

        if n >biggest:
            biggest = n

    return biggest


def find_min(nums):

    smallest = nums[0]
    for n in nums:

        if n < smallest:
            smallest = n
    return smallest


def find_average(nums):
    total = 0
    for n in nums:
        total += n

    return total / len(nums)


if __name__ == "__main__":

    text = input("Enter numbers separated by commas: ")

    nums = [int(part) for part in text.split(",")]

    if len(nums) == 0:
        print("No numbers entered.")
    else:
        print(f"Max: {find_max(nums)}")
        print(f"Min: {find_min(nums)}")
        print(f"Average: {find_average(nums):.2f}")