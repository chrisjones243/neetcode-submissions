class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        nums.sort()

        n: int = len(nums)
        seen = set()
        res = set()

        for j in range(n):
            for k in range (j + 1, n):
                need = -nums[j] - nums[k]
                if need in seen:
                    res.add((need, nums[j], nums[k]))
            seen.add(nums[j])

        return [list(t) for t in res]


        # for i, cur_num in enumerate(nums):
        #     if i > 0 and cur_num == nums[i - 1]:
        #         continue

        #     left = i + 1
        #     right = len(nums) - 1

        #     while left < right:
        #         total = cur_num + nums[left] + nums[right]

        #         if total == 0:
        #             out = sorted([cur_num, nums[left], nums[right]])

        #             if out not in result:
        #                 result.append(out)

        #             left += 1
        #             right -= 1

        #             while left < right and nums[left] == nums[left - 1]:
        #                 left += 1
        #             while left < right and nums[right] == nums[right + 1]:
        #                 right -= 1

        #         elif total > 0:
        #             right -= 1
        #         elif total < 0:
        #             left += 1
        
        return list(result)