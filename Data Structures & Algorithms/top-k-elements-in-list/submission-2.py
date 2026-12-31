# # take a map with key as number in nums and values as their count
# # retrive all the values and return the highest values 
# # return the key associated with it 


# inserting into hashmap ---> 0(n)
# retiver all the values and finding the largest one take 0(n)
# and retrun ---> 0(1)

# overall time complexity : 0(n)
# overall space complexity : o(n)


# Approach 2 : 
#  sort the array 
#  and keep the counter when you get bigger counter increment it
#  return the counter 

# time complexity :- n long n
# space complexity : o(1)


# approch 3:
#  use priority queue as heap and saved the values as tuple...not sure 

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        freq = [[] for i in range(len(nums) + 1)]


        for n in nums:
            count[n] = 1 + count.get(n , 0)

        
        for n , c in count.items():
            freq[c].append(n)

        res = []

        for i in range(len(freq) - 1 , 0 , -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res


       






# time complexity :- nlogk 
# space complexity : o (n + k)
















        