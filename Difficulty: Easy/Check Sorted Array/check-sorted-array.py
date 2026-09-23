class Solution:
    def isSorted(self, arr):
        n=len(arr)
        a=arr[0]
        for i in range(1,n):
            if arr[i]>=arr[i-1]:
                continue
            else:
                return False
                break
        return True