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
        res = {}

        for n in nums:
            res[n] = 1 + res.get(n , 0)

        arr = []

        for num , cnt in res.items():
            arr.append([cnt , num])

        arr.sort()

        resList = []

        while len(resList) < k:
            resList.append(arr.pop()[1])
        
        return resList

        