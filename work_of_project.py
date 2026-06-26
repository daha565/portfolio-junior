import random
choices = ["камень", "ножницы", "бумага"] 
def get_computer_choice():
    vibor = random.choice(choices)
    return vibor
def determine_winner(player,computer):
    if (player == "камень" and computer == "ножницы") or \
           (player == "ножницы" and computer == "бумага") or \
           (player == "бумага" and computer == "камень"):
            return "player"
    elif player == computer:
            return "draw"
    else:
            return "computer"
def main():
    print("Здраствуйте! Эта игра камень,ножницы,бумага.")
    player_score = 0
    computer_score = 0
    while player_score < 3 and computer_score < 3:
        
        player = input(" Ваш выбор (камень/ножницы/бумага): ").lower()
       
        computer_choice = get_computer_choice()
        print("Computer:", computer_choice)
        winner = determine_winner(player,computer_choice)

        if winner == "player":
              player_score += 1
              print('You are winner')
              print(f"Score: {player_score} - {computer_score}")
        elif winner == "computer":
              computer_score += 1
              print("The computer is winner")
              print(f"Score: {player_score} - {computer_score}")
        else:
              print("draw")
          
    print(f"Score: {player_score} - {computer_score}")
    if player_score == 3:
      print("Поздравляем! Вы победили в игре!")
    else:
      print("Игра окончена. Победил компьютер.")
main()








    
    
    