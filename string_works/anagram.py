#anagram is when the characters of two words are having same letters in difeerent order and letters having same frequency

word1 = "silent"

word2 = "listen"

anagram = True

for ch in word1: #ch=s
    
    if word1.count(ch) != word2.count(ch):
        
        anagram = False

        break

print(anagram)
