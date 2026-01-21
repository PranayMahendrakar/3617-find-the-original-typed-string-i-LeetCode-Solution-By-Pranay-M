class Solution:
    def possibleStringCount(self, word: str) -> int:
        # Count groups of consecutive same characters
        # For each group of size k > 1, we have k-1 ways to reduce it (or keep it as is)
        # Plus 1 for the original string
        count = 1  # original string
        i = 0
        while i < len(word):
            j = i
            while j < len(word) and word[j] == word[i]:
                j += 1
            # Group of size j-i
            group_size = j - i
            if group_size > 1:
                count += group_size - 1
            i = j
        return count