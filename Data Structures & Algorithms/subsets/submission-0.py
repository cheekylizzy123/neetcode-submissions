class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result=[]

        # use recursion 
        def backtrack(index, current_subset):
            # base case : reach end of array
            if index == len(nums):
                result.append(list(current_subset))
                return
            
            #choice 1: include this element 
            current_subset.append(nums[index])
            backtrack(index+1,current_subset)

            #backtrack: undo choice 1 before choice 2 
            current_subset.pop()

            #choice 2: exclude nums[index]
            backtrack(index+1,current_subset)
            
        backtrack(0,[])
        return result

            

        