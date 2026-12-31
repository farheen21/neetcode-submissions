# Notes :- 
#   1) take the string 
#   2) convert it into char array
#   3) Sort the array 
#   4) use the sorted string as key
#   5) group the all the string having the same key 
# sorted do return list of sorted character hence using join to append them



class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for s in strs:
            sortedS = ''.join(sorted(s))
            res[sortedS].append(s)
        

        return list(res.values())