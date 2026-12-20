class Solution:
    def moveZeroes(self,n):
        j=0

        for i in range(len(n)):
            if n[i]!=0:
                n[j]=n[i]
                j+=1

        while j<len(n):
            n[j]=0
            j+=1
