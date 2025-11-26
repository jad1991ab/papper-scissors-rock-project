import random
print("\nWelcome to the Rock, Paper, Scissors game:\n")

confirm =input("Press Enter to continue or type (Help) for the rules \n").lower()
if confirm == "help" :
    
    print(  """
            ********** RULES **********   
        1) You choose and the computer chooses
        2) Rock smashes Scissors -> Rock wins
        3) Scissors cut Paper -> Scissors wins
        4) Paper covers Rock -> Paper wins

            """)

user_choice = input("Enter yor choice (rock, paper, scissors): ").lower()



paper_symbol = ( " ✋"  ) 
rock_symbol = (" 𖢻 ")
scissors_symbol = (" ✂️ ")


if user_choice not in ["rock", "paper", "scissors"]:
    print("Invalide choice. Please run the program again and choose rock, paper, or scissors.")

else:
    if user_choice  == "rock" :
        print(f"\nYou chose: {rock_symbol}\n")

    if user_choice  == "paper" :
        print(f"\nYou chose: {paper_symbol}\n")

    if user_choice  == "scissors" :
        print(f"\nYou chose: {scissors_symbol}\n")


Computer_choice = random.choice(["rock", "paper", "scissors"])

if Computer_choice  == "rock" :
        print(f"\nComputer chose: {rock_symbol}\n")

if Computer_choice  == "paper" :
        print(f"\nComputer chose: {paper_symbol}\n")

if Computer_choice  == "scissors" :
        print(f"\nComputer chose: {scissors_symbol}\n")


# Determine the winner:

if user_choice == Computer_choice:
   print("It's a tie =") 
   
elif (
    user_choice  == "rock" and Computer_choice  == "scissors"
    or
    user_choice  == "paper" and Computer_choice  == "rock"
    or
    user_choice  == "scissors" and Computer_choice  == "paper"
    
    ):
        print(f"You win! {user_choice} beats {Computer_choice} :")

else:    

    print("You lose :")
