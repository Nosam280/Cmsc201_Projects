# File:    tactego.py
# Author:  Mason Renzo
# Date:    11/21/25
# Section: 50
# E-mail:  mrenzo2@umbc.edu
# Description:
# This file lets you play a game called tactego it is a simplified version of the game Stratego


import random

def create_the_board(length, width):
    """
    :param length: the length of the board gotten fron the user
    :param width: the width of the board gotten fron the user
    :return: the outline of the board that is blank
    """
    the_board = []
    for i in range(length + 1):
        new_row = []
        if i == 0:
            for j in range(width + 1):
                if j == 0:
                    new_row.append(BLANK_SPACE)
                else:
                    new_row.append(f"{j - 1} ")
        else:
            for j in range(width + 1):
                if j == 0:
                    new_row.append(f"{i - 1} ")
                else:
                    new_row.append(BLANK_SPACE)
        the_board.append(new_row)
    return the_board


def pieces_into_list(pieces_file, red_or_blue):
    """
    :param pieces_file: the name of the file of the pieces the user want to use
    :param red_or_blue: if it is making the list for red or blue
    :return: a shuffled list of all the pieces
    """
    file = open(pieces_file, 'r')
    file_list = file.read().split('\n')
    list_of_pieces = []

    for piece in file_list:
        piece = piece.split()
        if piece[0] == FLAG:
            list_of_pieces.append(red_or_blue + piece[0])
        else:
            for i in range(int(piece[1])):
                list_of_pieces.append(red_or_blue + piece[0])
    file.close()
    random.shuffle(list_of_pieces)
    return list_of_pieces


def populate_the_board(pieces_file, board, length, width):
    """
    :param pieces_file: the name of the file of the pieces the user want to use
    :param board: the 2d list of the blank board
    :param length: the length of the board gotten fron the user
    :param width: the width of the board gotten fron the user
    :return: the board the is filled with the pieces
    """
    red_list = pieces_into_list(pieces_file, RED)
    blue_list = pieces_into_list(pieces_file, BLUE)
    if len(red_list) + len(blue_list) > length * width:
        return False
    else:
        r = 0
        b = 0
        for i in range(1, (len(red_list) // width) + 2):
            if i == (len(red_list) // width) + 1:
                for j in range((len(red_list) % width) + 1):
                    if not j == 0:
                        board[i][j] = red_list[r]
                        r += 1
            else:
                for j in range(len(board[i])):
                    if not j == 0:
                        board[i][j] = red_list[r]
                        r += 1

        for i in range(length, length - (len(blue_list) // width) - 1, -1):
            if i == length - (len(blue_list) // width):
                for j in range((len(blue_list) % width) + 1):
                    if not j == 0:
                        board[i][j] = blue_list[b]
                        b += 1
            else:
                for j in range(len(board[i])):
                    if not j == 0:
                        board[i][j] = blue_list[b]
                        b += 1
        return True



def display(board):
    """
    :param board: the 2D list of board in any state
    :return: it prints the board for the user
    """
    for i in range(len(board)):
        print(GAP.join(board[i]))


def check_starting_position(turn_num, x_pos, y_pos, board):
    """
    :param turn_num: the number of the turns that have been played
    :param x_pos: the x position of the starting move
    :param y_pos: the y position of the starting move
    :param board: the 2D list of board in any state
    :return: 0 if it is not a legal move, 1 if it is a legal move, 2 is it is the flag
    """
    red_or_blue = ""
    if turn_num % 2 == 0:
        red_or_blue += RED
    elif turn_num % 2 == 1:
        red_or_blue += BLUE
    if not 0 <= x_pos < len(board) - 1:
        return 0
    elif not 0 <= y_pos < len(board[0]) - 1:
        return 0
    elif board[x_pos + 1][y_pos + 1][0] != red_or_blue:
        return 0
    elif board[x_pos + 1][y_pos + 1][1] == FLAG:
        return 2
    elif board[x_pos + 1][y_pos + 1][1] == MINE:
        return 0
    else:
        return 1


def check_ending_position(turn_num, start_x, start_y, end_x, end_y, board):
    """
    :param turn_num:
    :param start_x: the x position of the starting move
    :param start_y: the y position of the starting move
    :param end_x: the x position of the ending move
    :param end_y: the y position of the ending move
    :param board: the 2D list of board in any state
    :return: 0 if not valid move, 1 if valid move, 2 is it is the get in to fight, 3 if is captured a flag
    """
    delt_x = end_x - start_x
    delt_y = end_y - start_y
    attacker = ""
    defender = ""
    if turn_num % 2 == 0:
        attacker = RED
        defender = BLUE
    elif turn_num % 2 == 1:
        attacker = BLUE
        defender = RED

    if abs(delt_x) > 1 or abs(delt_y) > 1:
        return 0
    elif board[end_x + 1][end_y + 1][0] == attacker:
        return 0
    elif board[end_x + 1][end_y + 1][0] == defender:
        if board[end_x + 1][end_y + 1][1] == FLAG:
            return 3
        else:
            return 2
    else:
        return 1


def combat(start_x, start_y, end_x, end_y, board):
    """
    :param start_x: the x position of the starting move
    :param start_y: the y position of the starting move
    :param end_x: the x position of the ending move
    :param end_y: the y position of the ending move
    :param board: the 2D list of board in any state
    :return: it moves the piece according to the resalt of the combat
    """
    attacker_power = board[start_x + 1][start_y + 1][1]
    defender_power = board[end_x + 1][end_y + 1][1]
    if attacker_power == SAPPER and defender_power == MINE:
        move_pieces(start_x, start_y, end_x, end_y, board)
    elif defender_power == MINE:
        board[start_x + 1][start_y + 1] = BLANK_SPACE
        board[end_x + 1][end_y + 1] = BLANK_SPACE
    elif defender_power == SAPPER:
        move_pieces(start_x, start_y, end_x, end_y, board)
    elif attacker_power == ASSASSIN:
        move_pieces(start_x, start_y, end_x, end_y, board)
    elif defender_power == ASSASSIN:
        move_pieces(start_x, start_y, end_x, end_y, board)
    elif attacker_power >= defender_power:
        move_pieces(start_x, start_y, end_x, end_y, board)
    else:
        board[start_x + 1][start_y + 1] = BLANK_SPACE


def move_pieces(start_x, start_y, end_x, end_y, board):
    """
    :param start_x: the x position of the starting move
    :param start_y: the y position of the starting move
    :param end_x: the x position of the ending move
    :param end_y: the y position of the ending move
    :param board: the 2D list of board in any state
    :return: move the piece to the correct position
    """
    the_piece = board[start_x + 1][start_y + 1]
    board[end_x + 1][end_y + 1] = the_piece
    board[start_x + 1][start_y + 1] = BLANK_SPACE


def num_of_flags(board):
    """
    :param board: the 2D list of board in any state
    :return: the number of red and blue flags
    """
    red_flags = 0
    blue_flags = 0
    for i in range(len(board)):
        for j in range(len(board[i])):
            if board[i][j] == RED + FLAG:
                red_flags += 1
            elif board[i][j] == BLUE + FLAG:
                blue_flags += 1
    return red_flags, blue_flags


def tactego(pieces_file, length, width):
    """
    :param pieces_file: the name of the file that contains the pieces list
    :param length: the length of the board
    :param width: the width of the board
    :return: plays the game
    """
    the_board = create_the_board(length, width)
    the_new_board = populate_the_board(pieces_file, the_board, length, width)
    if the_new_board:
        display(the_board)
        num_red_flags, num_blue_flags = int(num_of_flags(the_board)[0]), int(num_of_flags(the_board)[1])
        turn_num = 0

        while num_red_flags != 0 and num_blue_flags != 0:
            next_move_start = input("Select Piece to Move by Position >> ").strip().split()
            start_x_pos = int(next_move_start[0])
            start_y_pos = int(next_move_start[1])
            start_check = check_starting_position(turn_num, start_x_pos, start_y_pos, the_board)
            if start_check == 0:
                print("Invalid Move")

            elif start_check == 2:
                print("You cna not move your flag")

            elif start_check == 1:
                next_move_end = input("Select Position to move Piece >> ").strip().split()
                end_x_pos = int(next_move_end[0])
                end_y_pos = int(next_move_end[1])
                end_check = check_ending_position(turn_num, start_x_pos, start_y_pos, end_x_pos, end_y_pos, the_board)
                if end_check == 0:
                    print("Invalid Move")

                elif end_check == 1:
                    move_pieces(start_x_pos, start_y_pos, end_x_pos, end_y_pos, the_board)
                    display(the_board)
                    turn_num += 1

                elif end_check == 2:
                    combat(start_x_pos, start_y_pos, end_x_pos, end_y_pos, the_board)
                    display(the_board)
                    turn_num += 1

                elif end_check == 3:
                    move_pieces(start_x_pos, start_y_pos, end_x_pos, end_y_pos, the_board)
                    display(the_board)
            num_red_flags, num_blue_flags = int(num_of_flags(the_board)[0]), int(num_of_flags(the_board)[1])

        the_winner = ""
        if num_red_flags > 0:
            the_winner = RED
        elif num_blue_flags > 0:
            the_winner = BLUE
        print(f"{the_winner} has won the game")
    else:
        print("The board in to small")


if __name__ == '__main__':
    FLAG = "F"
    BLANK_SPACE = "  "
    GAP = "  "
    RED = "R"
    BLUE = "B"
    ASSASSIN = "A"
    SAPPER = "S"
    MINE = "M"
    random.seed(input('What is seed? '))
    file_name = input('What is the filename for the pieces? ')
    the_length = int(input('What is the length? '))
    the_width = int(input('What is the width? '))
    tactego(file_name, the_length, the_width)

