class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        footprints = {}
        for s in strs:
            f = "".join(sorted(s))
            if f in footprints:
                footprints[f].append(s)
            else:
                footprints[f] = [s]
        return list(footprints.values())

        