class Solution:
    #Rules set by me: starts with "length(strs[i])*" then each word continues
    def encode(self, strs: List[str]) -> str:

        encoded_string=""
        
        for strn in strs:
            length=len(strn)
            encoded_string+=str(length)
            encoded_string+="*"
            encoded_string+=strn
        return encoded_string


    def decode(self, s: str) -> List[str]:
        decoded_list=[]

        i=0
        while i<len(s):
            j=i
            while s[j]!="*":
                j+=1
            start=j+1
            end=int(s[i:j])+start
            word=s[start:end]
            decoded_list.append(word)
            i=end
        return decoded_list;

