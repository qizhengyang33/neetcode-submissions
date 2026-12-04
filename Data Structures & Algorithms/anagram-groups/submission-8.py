class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        tmp = defaultdict(list)

        for s in strs:
            sortedS = "".join(sorted(s))
            tmp[sortedS].append(s)

        return list(tmp.values())

