"""
Hospital Token Generator
    - Generate tokens continuously.
    - Stop when the user enters 'exit'.

"""

token =1

while True:

    choice = input("Enter to generate tokens or type 'exit' to stop:")

    if choice.lower() == "exit":

        break

    print("Token number is:",token)

    token += 1

print("Token generation stopped")
