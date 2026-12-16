class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
            DupSet = set()

            for n in nums:
                if n in DupSet:
                    return True

                DupSet.add(n)
            return False