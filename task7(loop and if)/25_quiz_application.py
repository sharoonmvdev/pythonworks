"""
 Quiz Application
    - Ask multiple questions.
    - Calculate and display final score.

"""

score = 0

answer = int(input("a)What is 10+5?:"))

if answer == 15:

    score += 1

answer = input("b)Which language is spoken in Kerala?:")

if answer.lower() == "malayalam":

    score +=1

answer = input("c)Name of movie directed by Jithu Madhavan with lead role as Fahad Fasil?:")

if answer.lower() == "aavesham":

    score += 1

print("Total score:",score,"Out of 3")


