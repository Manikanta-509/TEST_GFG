class Solution:
    def longestSubarray(self, arr, k):
        d={0:-1}
        total=0
        max1=0
        for i in range(len(arr)):
            total+=arr[i]
            if total-k in d:
                count=i-d[total-k]
                if count>max1:
                    max1=count
            if total not in d:
                d[total]=i
        return max1
