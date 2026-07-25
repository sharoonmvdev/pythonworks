# check that word1 is in word 2


note = "dam"

magazine = "madam"

counter_word = True

for ch in note:  #ch = p

    if magazine.find(ch) == -1:  #find use cheyyunath,if the character is not present find method returns -1

        counter_word = False

        break

print(counter_word)



