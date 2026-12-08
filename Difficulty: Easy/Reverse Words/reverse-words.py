class Solution:
    def reverseWords(self, s):
        
    
        s = list(s)

        # Reverse entire string
        left = 0
        right = len(s) - 1

        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1

        result = ""

        for i in s:
            result += i

        # Split using dots
        result = result.split('.')

        ans = ""

        for i in result:
            if i != "":
                rev = ""

                # Reverse individual word
                for j in range(len(i)):
                    rev = i[j] + rev

                if ans != "":
                    ans += "."

                ans += rev

        return ans

