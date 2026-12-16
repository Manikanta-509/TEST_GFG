class Solution:

	
	def search(self,pat, txt):
	    # code here
	    k=len(pat)
	    d1={}
	    for i in pat:
	        d1[i]=d1.get(i,0)+1
	    d2={}
	    j=0
	    c=0
	    for i in range(len(txt)):
	        d2[txt[i]]=d2.get(txt[i],0)+1
	        if i>=k:
	            ch=txt[j]
	            d2[ch]=d2[ch]-1
	            if d2[ch]==0:
	                d2.pop(ch)
	            j+=1
	        if i>=k-1:
	            if d1==d2:
	                c+=1
	    return c