class Solution:
    def hasDuplicate(self, nums: list[int]) -> bool:
        st = set()
        for num in nums:
            if num in st:
                return True
            st.add(num)
        return False

if __name__ == "__main__":
    sol = Solution()
    assert sol.hasDuplicate([1,2,3,3]) == True
    assert sol.hasDuplicate([1,2,3,4]) == False
