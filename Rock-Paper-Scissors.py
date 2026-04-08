import random

def game_win(computer, user):
    if computer == user :
        return None
    #rock vs sissors
    if computer == "rock" and user == "sissors":
        return False
    if computer == "sissors" and user == "rock":
        return True
    #siscors vs paper
    if computer == "sissors" and user == "paper":
        return False
    if computer == "paper" and user == "sissors":
        return True
    #paper vs rock
    if computer == "paper" and user == "rock":
        return False
    if computer == "rock" and user == "paper":
        return True

rand_no = random.randint(1, 3)

print("Computer's choice is: rock, paper, sissors ", end="")

if rand_no == 1:
    computer = "rock"
elif rand_no == 2:
    computer = "paper" 
else:
    computer = "scissors"

user = input("Enter your choice (rock, paper, scissors): ").lower()

result = game_win(computer, user)
print(f"Computer chose: {computer}")
print(f"You chose: {user}")

if result is None:
    print("It's a tie!")
elif result:
    print("You win!")
else:
    print("Computer wins!")
