import random
print('Welcome to Rock, Paper and Scissor game')
game_components=['rock', 'paper', 'scissor']
player1=input("Enter your choice (rock/paper/scissor): ").lower()
player2=random.choice(game_components)
print(f"Your choice: {player1}")
print(f"Computer choice: {player2}")
if(player1 in game_components):
    if(player1==player2):
        print('The game is tie!')
    elif(player1=='rock' and player2=='paper'):
        print("You lose! Paper beats rock")
    elif(player1=='rock' and player2=='scissor'):
        print("You win! Rock beats scissor")
    elif(player1=='paper' and player2=='rock'):
        print("You win! Paper beats rock")
    elif(player1=='paper' and player2=='scissor'):
        print("You lose! Scissor cuts the paper")
    elif(player1=='scissor' and player2=='rock'):
        print("You lose! Rock beats scissor")
    elif(player1=='scissor' and player2=='paper'):
        print("You win! Scissor cuts paper")
else:
    print("Invalid choice! Please enter rock, paper, or scissor.")
