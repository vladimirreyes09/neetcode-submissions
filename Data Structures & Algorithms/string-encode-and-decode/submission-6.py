class Solution:
    def __init__(self):
        self.key = 28;

    def encode(self, strs: List[str]) -> str:
        if not len(strs):
            return ""
        encoded = "";
        for word in strs:
            encoded += ''.join([chr(ord(l)^self.key) for l in word])

            encoded += '\0'
        return encoded

    def decode(self, s: str) -> List[str]:
        res = []

        if s == "":
            return res
        
        word = ""

        for letter in s:
            decoded_letter = chr(ord(letter)^self.key)

            if letter == '\0':
                res.append(word)
                word = ''
            
            else:
                word += decoded_letter

        return res
