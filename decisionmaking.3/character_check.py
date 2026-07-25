
char = input("Enter a character:").lower()

match (char):

    case 'a'|'e'|'i'|'o'|'u': 

        print("vowels")

    case _:

        print("consonant")
        