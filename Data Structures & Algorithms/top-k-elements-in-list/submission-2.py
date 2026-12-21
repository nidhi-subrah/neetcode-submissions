class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #Find k most frequent elements
        #o(n) time
        count={} #hashmap
        freq=[[] for i in range (len(nums) +1)]

        for n in nums:
            count[n]= 1 + count.get(n, 0) #count how many times each number in n occurs (0 if not there)
        for n,c in count.items(): #For every num and count
            freq[c].append(n) 
        res=[]
        for i in range(len(freq)-1, 0, -1):
            for n in freq[i]:
                res.append(n)
                if len(res)==k:
                    return res








        