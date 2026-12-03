
class Solution:
    def maxProfit(self, arr):
        result=0
        i=0
        while i<len(arr)-1:
            while i<len(arr)-1 and arr[i+1]<=arr[i]:
                i+=1
            if i==len(arr)-1:
                break
            buy=i
            i+=1
            while i<len(arr)-1 and arr[i+1]>=arr[i]:
                i+=1
            sell=i
            result+=arr[sell]-arr[buy]
        return result

        # code here



        # code here

            