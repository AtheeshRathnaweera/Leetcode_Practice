# Solution 01
# class Solution:
#     alphabet_map = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
#     def replaceDigits(self, s: str) -> str:
#         new_s = ''
#         for i, char in enumerate(s):
#             if i % 2 != 0:
#                 new_s += self.alphabet_map[self.alphabet_map.index(s[i-1]) + int(char)]
#             else:
#                 new_s += char
#         return new_s

# Solution 02
class Solution:
    def replaceDigits(self, s: str) -> str:
        new_s = ''
        for i, char in enumerate(s):
            if i % 2 != 0:
                new_s += chr(ord(s[i-1]) + int(char))
            else:
                new_s += char
        return new_s
            
print(f"\nreceived: {Solution().replaceDigits(s = '')}\nExpected: ")
print(f"\nreceived: {Solution().replaceDigits(s = 'a1c1e1')}\nExpected: abcdef")
print(f"\nreceived: {Solution().replaceDigits(s = 'a1b2c3d4e')}\nExpected: abbdcfdhe")
print(f"\nreceived: {Solution().replaceDigits(s = 'z0a1')}\nExpected: zzab")
print(f"\nreceived: {Solution().replaceDigits(s = 'n7r3r5j7')}\nExpected: nururwjq")

