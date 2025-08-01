board = list(range(1,10))

def table():
    for i in range(3):
        print('------------')
        print(board[i*3],'|',board[1+i*3],'|',board[2+i*3])


def game_step(index,player):
    try:
        if int(index) > 10 or int(index) <0 or board[int(index)-1] in ('X', 'O'):
            print('Неправильное число')
            return False
        else:
            board[int(index)-1] = player
            return True  
    except:
        return False   

            


def check_win(value):
    combinations =((0,1,2),(3,4,5),(6,7,8),
    (0,3,6),(1,4,7),(2,5,8,),
    (0,4,8),(2,4,6))

    for i in combinations:
        if board[i[0]] == board[i[1]] and board[i[0]] == board[i[2]]:
            print(f'Winner {board[i[0]]}')
            return True

    return False
        

def start_game():
    current_player = 'X'
    step = 1
    table()

    while step < 10 and check_win(current_player) == False:
        index = input(f'Ход за игроком-{current_player}:')
        if index == '0':
            print('Игра окончена раньше времени')
            break
        if game_step(index,current_player):
            if current_player == 'X':
                current_player = 'O'
            else:
                current_player ='X'    
            step += 1
        if step == 10 and check_win(current_player) == False:
            table()
            print('Игра окончена. Ничья')
            break                 
        table() 
        

    
    
    

        

start_game()
