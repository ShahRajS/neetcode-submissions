class Solution:

    def encode(self, strs: List[str]) -> str:
        enc_str = ""
        for word in strs:
            enc_str += (word)
            enc_str += "©"
        return enc_str

    def decode(self, s: str) -> List[str]:
        dec_list = []
        temp_str = ""
        for letter in s:
            if letter != "©":
                temp_str += letter
            else:
                dec_list.append(temp_str)
                temp_str = ""
        return dec_list
