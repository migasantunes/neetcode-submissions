class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        
        res = []

        for i in range(len(nums) - 2):
            l = i + 1
            r = len(nums) - 1

            while l < r:
                # while l < r and nums[l] == nums[l + 1]:
                #     l += 1

                value = nums[i] + nums[l] + nums[r]
                    
                if value < 0:
                    l += 1
                elif value > 0:
                    r -= 1
                else:
                    if [nums[i], nums[l], nums[r]] not in res:
                        res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
        
        return res