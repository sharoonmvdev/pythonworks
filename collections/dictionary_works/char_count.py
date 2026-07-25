#have to find the character count,first we initialize a empty dictionary,iterate the characters,if the character is not present in the empty dictionary,add the character with value 1,if it is present in the empty dictionary update the current value by adding one

word = "HELLO"

char_count = {}   # empty dictionary

for ch in word:

    if ch in char_count:

        char_count[ch] += 1

    else:

        char_count[ch] = 1

print(char_count)



