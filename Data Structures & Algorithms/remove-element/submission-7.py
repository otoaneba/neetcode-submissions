class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        writeIndex = 0
        # swapped = 0
        for read in range(len(nums)):
            if nums[writeIndex] != val:
                writeIndex += 1
                
            elif nums[writeIndex] == val and nums[read] != val:
                nums[writeIndex], nums[read] = nums[read], nums[writeIndex]
                # swapped += 1
                writeIndex += 1
       
        return writeIndex