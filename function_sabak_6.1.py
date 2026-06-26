import time

time_player1 = 0
time_player2 = 0
current_player = 1

while True:
    print(f"Ход Игрока {current_player}. Нажмите Enter для завершения хода (или введите 'q' для выхода).")
   
    start_time = time.time()
    choice = input()
    end_time = time.time()
    
    if choice.lower() == 'q':

        break
        
    elapsed = end_time - start_time
    
    if current_player == 1:
        time_player1 += elapsed
        current_player = 2
    else:
        time_player2 += elapsed
        current_player = 1
        
    print(f"Игрок 1: {time_player1:.2f} сек. | Игрок 2: {time_player2:.2f} сек.")
