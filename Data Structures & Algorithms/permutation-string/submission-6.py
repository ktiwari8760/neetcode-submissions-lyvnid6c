class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False
        s1_freq=[0] * 26
        for ele in s1:
            s1_freq[ord(ele) - ord('a')] += 1
        
        s2_window_freq = [0] * 26
        for i in range(len(s1)):
            ele = s2[i]
            s2_window_freq[ord(ele) - ord('a')] += 1
        if s2_window_freq == s1_freq:
                return True
        left = 0
        for right in range(len(s1) , len(s2)):
            ele = s2[right]
            s2_window_freq[ord(ele) - ord('a')] += 1
            s2_window_freq[ord(s2[left]) - ord('a')] -= 1
            left += 1
            if s2_window_freq == s1_freq:
                return True
        return False
