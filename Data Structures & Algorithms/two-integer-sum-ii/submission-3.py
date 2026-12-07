class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # think two pointers 
        low = 0 
        high = len(numbers)-1
        while True:
            temp_sum = numbers[low]+numbers[high]
            if temp_sum == target:
                return [low+1, high+1]
            elif temp_sum > target:
                high -=1
            else:
                low+=1
        
            
        