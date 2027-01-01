class Solution:
    def countOfSubstrings(self, word: str, k: int) -> int:
        # opt sol 
        # get all the substrings that contins at least k and then remve the at least (k + 1) soo u get exactly k 
        def atLeast(k):
            vowel = defaultdict(int)
            conso = 0 
            res = 0 
            l = 0 

            for r in range(len(word)):
                if word[r] in "aeiou":
                    vowel[word[r]] += 1

                else:
                    conso += 1

                # meet the condition every vowel is present and contining atleast k consonants 
                while len(vowel) == 5 and conso >= k:
                    res += (len(word) - r)

                    if word[l] in "aeiou":
                        vowel[word[l]] -= 1
                    
                    else:
                        conso -= 1

                    # delete it if has frequency of zero 
                    if vowel[word[l]] == 0:
                        del vowel[word[l]]
                    
                    l += 1
            return res

        return atLeast(k) - atLeast(k + 1)
                    
                    
