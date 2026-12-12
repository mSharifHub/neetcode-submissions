class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False


        m, n = len(s1), len(s2)

        need = [0] * 26
        window = [0] * 26

        for idx in range(m):
            need[ord(s1[idx]) - ord("a")] +=1
            window[ord(s2[idx]) - ord("a")] +=1


        if need == window:
            return True


        for right in range(m,n):
            entering = ord(s2[right])- ord("a")
            leaving = ord(s2[right - m]) - ord("a")

            window[entering] +=1
            window[leaving] -=1

            if need == window:
                return True

        return False
 
        

        
        