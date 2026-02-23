
a1 = ' '
a2 = ' '
a3 = ' '
b1 = ' '
b2 = ' '
b3 = ' '
c1 = ' '
c2 = ' '
c3 = ' '

marked_list = []
xturn = True
oturn = False
game_end = False

board = f'a | {a1} | {a2} | {a3} | \n' \
        f'  |---+---+---|\n' \
        f'b | {b1} | {b2} | {b3} | \n' \
        f'  |---+---+---|\n' \
        f'c | {c1} | {c2} | {c3} | \n' \
        f'  |---+---+---|\n' \
        f'    1 | 2 | 3 \n'
print(board)

def xchange_board(m):
    global a1, a2, a3, b1, b2, b3, c1, c2, c3, board, xturn, oturn, marked_list, board, game_end
    valid_input = True
    for mem in marked_list:
        if m == mem:
            print('This cell is already marked. Please choose another one.')
            return False
        
    if game_end == False and valid_input == True:
        if m == 'a1':
            a1 = 'X'
            xturn = False
            marked_list.append(m)
        elif m == 'a2':
            a2 = 'X'
            xturn = False
            marked_list.append(m)
        elif m == 'a3':
            a3 = 'X'
            xturn = False
            marked_list.append(m)
        elif m == 'b1':
            b1 = 'X'
            xturn = False
            marked_list.append(m)
        elif m == 'b2':
            b2 = 'X'
            xturn = False
            marked_list.append(m)
        elif m == 'b3':
            b3 = 'X'
            xturn = False
            marked_list.append(m)
        elif m == 'c1':
            c1 = 'X'
            xturn = False
            marked_list.append(m)
        elif m == 'c2':
            c2 = 'X'
            xturn = False
            marked_list.append(m)
        elif m == 'c3':
            c3 = 'X'
            xturn = False
            marked_list.append(m)
        else:   
            print('Invalid move. Please enter a valid cell (e.g., a1, b2, c3).')
            return False
        board = f'a | {a1} | {a2} | {a3} | \n' \
                f'  |---+---+---|\n' \
                f'b | {b1} | {b2} | {b3} | \n' \
                f'  |---+---+---|\n' \
                f'c | {c1} | {c2} | {c3} | \n' \
                f'  |---+---+---|\n' \
                f'    1 | 2 | 3 \n'
        check_winner()
        return True

def ochange_board(m):
    global a1, a2, a3, b1, b2, b3, c1, c2, c3, board, xturn, oturn, marked_list, board, game_end
    valid_input = True
    for mem in marked_list:
        if m == mem:
            print('This cell is already marked. Please choose another one.')
            return False

    if game_end == False and valid_input == True:
        if m == 'a1':
            a1 = 'O'
            oturn = False
            marked_list.append(m)
        elif m == 'a2':
            a2 = 'O'
            oturn = False
            marked_list.append(m)
        elif m == 'a3':
            a3 = 'O'
            oturn = False
            marked_list.append(m)
        elif m == 'b1':
            b1 = 'O'
            oturn = False
            marked_list.append(m)
        elif m == 'b2':
            b2 = 'O'
            oturn = False
            marked_list.append(m)
        elif m == 'b3':
            b3 = 'O'
            oturn = False
            marked_list.append(m)
        elif m == 'c1':
            c1 = 'O'
            oturn = False
            marked_list.append(m)
        elif m == 'c2':
            c2 = 'O'
            oturn = False
            marked_list.append(m)
        elif m == 'c3':
            c3 = 'O'
            oturn = False
            marked_list.append(m)
        else:   
            print('Invalid move. Please enter a valid cell (e.g., a1, b2, c3).')
            return False
        board = f'a | {a1} | {a2} | {a3} | \n' \
                f'  |---+---+---|\n' \
                f'b | {b1} | {b2} | {b3} | \n' \
                f'  |---+---+---|\n' \
                f'c | {c1} | {c2} | {c3} | \n' \
                f'  |---+---+---|\n' \
                f'    1 | 2 | 3 \n'
        check_winner()
        return True

def check_winner():
    global game_end

    win_combinations = [
        (a1, a2, a3),
        (b1, b2, b3),
        (c1, c2, c3),
        (a1, b1, c1),
        (a2, b2, c2),
        (a3, b3, c3),
        (a1, b2, c3),
        (a3, b2, c1)
    ]

    for combo in win_combinations:
        if combo[0] == combo[1] == combo[2] and combo[0] != ' ':
            print(f'Player {combo[0]} wins!')
            game_end = True
            return

    if len(marked_list) == 9:
        print("It's a draw!")
        game_end = True

def check_list():
    return len(marked_list)

while game_end == False:

    if xturn == True:
        move = input("Player X, enter your move: ")
        valid = xchange_board(move)

        if valid:
            print(board)
            if game_end == False:
                xturn = False
                oturn = True

    if oturn == True:
        move = input("Player O, enter your move: ")
        valid = ochange_board(move)

        if valid:
            print(board)
            if game_end == False:
                oturn = False
                xturn = True