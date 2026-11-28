class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""
        if len(s) == len(t):
            dict1 = Counter(s)
            dict2 = Counter(t)
            if dict1 == dict2:
                return s
            else:
                return ""
        
        hash_t = Counter(t)
        hash_s = {}
        left= 0
        ans_left = -1
        ans_right = -1
        counter = 0
        for right in range(len(s)):
            hash_s[s[right]] = hash_s.get(s[right] , 0)+1
            if s[right] in hash_t and hash_s[s[right]] == hash_t[s[right]]:
                counter += 1
            while counter == len(hash_t):
                if ans_left == -1 or right - left + 1 < ans_right - ans_left + 1:
                    ans_left = left
                    ans_right = right

                hash_s[s[left]] -= 1
                if s[left] in hash_t and hash_s[s[left]] < hash_t[s[left]]:
                    counter -= 1
                left += 1
        if ans_left == -1:
            return ""
        return s[ans_left : ans_right+1]



        