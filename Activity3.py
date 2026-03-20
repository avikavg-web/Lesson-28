class pair_elements:
    def twoSum(self, nums, target):
        lookup = {}
        for i, num in enumerate(nums):
            diff = target - num
            if diff in lookup:
                return (lookup[diff], i)
            else:
                lookup[num] = i

value = int(input("Enter the target value: "))

print("Index 1 = %d, Index 2 = %d"%pair_elements().twoSum((10, 20, 30, 40, 50, 60, 70), value))