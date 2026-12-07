class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        dict={}
        for i in range(len(numbers)):
            diff = target - numbers[i]

            left = i + 1
            right = len(numbers) - 1

            while left <= right:
                mid = left + (right - left) // 2

                if numbers[mid] == diff:
                    return [i + 1, mid + 1]
                elif numbers[mid] < diff:
                    left = mid + 1
                else:
                    right = mid - 1