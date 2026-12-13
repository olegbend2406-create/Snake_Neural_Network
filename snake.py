# Snake game
import random
import msvcrt
import os

field_for_play = [0,0,0,0,0,0,0,0,0,0,
                  0,0,0,0,0,0,0,0,0,0,
                  0,0,0,0,0,0,0,0,0,0,
                  0,0,0,0,0,0,0,0,0,0,
                  0,0,0,0,0,0,0,0,0,0,
                  0,0,0,0,0,0,0,0,0,0,
                  0,0,0,0,0,0,0,0,0,0,
                  0,0,0,0,0,0,0,0,0,0,
                  0,0,0,0,0,0,0,0,0,0,
                  0,0,0,0,0,0,0,0,0,0,]

start_game = True
left_board = [0,10,20,30,40,50,60,70,80,90]
right_board = [9,19,29,39,49,59,69,79,89,99]
up_board = range(0,10)
down_board = range(90,100)
def tact(mov, op_direct):
    position_head_c = field_for_play.index(head) # Check current position
    for b in range(len(field_for_play)):
        if field_for_play[b] != 0:
            field_for_play[b] = field_for_play[b] - 1
    if mov.lower() == 'a':          #DIRECTION
        if op_direct == +1:            #right +1
            op_direct = -10
        elif op_direct == -10:         #up -10
            op_direct = -1             #left -1
        elif op_direct == -1:
            op_direct = +10            #down +10
        elif op_direct == +10:
            op_direct = +1
    elif mov.lower() == 'd':
        if op_direct == +1:
            op_direct = +10
        elif op_direct == +10:
            op_direct = -1
        elif op_direct == -1:
            op_direct = -10
        elif op_direct == -10:
            op_direct = +1
    else:
        pass

    if  (position_head_c in up_board and op_direct == -10
        or position_head_c in left_board and op_direct == -1
        or position_head_c in right_board and op_direct == +1
        or position_head_c in down_board and op_direct == +10):
            game = False
            print('Game over')
            return None, None, game
    position = position_head_c + op_direct
    field_for_play[position] = head
    game = True
    return head, op_direct, game

if start_game:
    head = 2
    field_for_play[35] = head
    field_for_play[34] = 1
    in_game = True
    val_direction = +1
    print(field_for_play[0:10])
    print(field_for_play[10:20])
    print(field_for_play[20:30])
    print(field_for_play[30:40])
    print(field_for_play[40:50])
    print(field_for_play[50:60])
    print(field_for_play[60:70])
    print(field_for_play[70:80])
    print(field_for_play[80:90])
    print(field_for_play[90:100])
    while in_game:
        move = msvcrt.getwch()
        head, val_direction, in_game = tact(move, val_direction)
        os.system('cls')
        print(field_for_play[0:10])
        print(field_for_play[10:20])
        print(field_for_play[20:30])
        print(field_for_play[30:40])
        print(field_for_play[40:50])
        print(field_for_play[50:60])
        print(field_for_play[60:70])
        print(field_for_play[70:80])
        print(field_for_play[80:90])
        print(field_for_play[90:100])

