
score_board = {
        
        "sanju": 23,
        "rithu": 18,
        "short": 24,
        "patel": 0

}

score_board["sanju"] = 0

score_board["patel"] += 20

score_board["brewis"] = 8

total = 0

for k in score_board:

    v = score_board[k]

    total += v

print(total)


for k in score_board:

    print(k,"=>",score_board[k])

    

