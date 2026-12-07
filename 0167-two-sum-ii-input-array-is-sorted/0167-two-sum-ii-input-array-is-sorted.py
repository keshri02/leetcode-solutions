class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        dict={}
        for i in range(len(numbers)):
            diff=target-numbers[i]
            if diff in dict:
                return[dict[diff]+1,i+1]
            dict[numbers[i]]=i

        