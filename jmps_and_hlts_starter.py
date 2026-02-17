# File:    jmps_and_hlts_starter.py
# Author:  Mason Renzo
# Date:    10/24/25
# Section: 50
# E-mail:  mrenzo2@umbc.edu
# Description:
# This file lets you play a game like shoots and ladders called jmps and hlts starter.


import random

GRID_WIDTH = 8
GRID_HEIGHT = 3
DICE_SIDES = 6
exit_sting = 'hlt'

def generate_random_map(length, the_seed=0):
    """
        :param length - the length of the map
        :param the_seed - the seed of the map
        :return: a randomly generated map based on a specific seed, and length.
    """
    if the_seed:
        random.seed(the_seed)
    map_list = []
    for _ in range(length - 2):
        random_points = random.randint(1, 100)
        random_position = random.randint(0, length - 1)
        map_list.append(random.choices(['nop', f'add {random_points}', f'sub {random_points}', f'mul {random_points}', f'jmp {random_position}', 'hlt'], weights=[5, 2, 2, 2, 3, 1], k=1)[0])

    return ['nop'] + map_list + ['hlt']


def make_grid(table_size):
    """
    :param table_size: this needs to be the length of the map
    :return: returns a display grid that you can then modify with fill_grid_square (it's a 2d-grid of characters)
    """
    floating_square_root = table_size ** (1 / 2)

    int_square_root = int(floating_square_root) + (1 if floating_square_root % 1 else 0)
    table_height = int_square_root
    if int_square_root * (int_square_root - 1) >= table_size:
        table_height -= 1

    the_display_grid = [[' ' if j % GRID_WIDTH else '*' for j in range(GRID_WIDTH * int_square_root + 1)]
                        if i % GRID_HEIGHT else ['*' for j in range(GRID_WIDTH * int_square_root + 1)]
                        for i in range(table_height * GRID_HEIGHT + 1)]
    return the_display_grid


def fill_grid_square(display_grid, size, index, message):
    """
    :param display_grid:  the grid that was made from make_grid
    :param size:  this needs to be the length of the total map, otherwise you may not be able to place things correctly.
    :param index: the index of the position where you want to display the message
    :param message: the message to display in the square at position index, separated by line returns.
    """
    floating_square_root = size ** (1 / 2)
    int_square_root = int(floating_square_root) + (1 if floating_square_root % 1 else 0)
    table_row = index // int_square_root
    table_col = index % int_square_root

    if table_row % 2 == 0:
        column_start = GRID_WIDTH * table_col
    else:
        column_start = GRID_WIDTH * (int_square_root - table_col - 1)

    for r, message_line in enumerate(message.split('\n')):
        for k, c in enumerate(message_line):
            display_grid[GRID_HEIGHT * table_row + 1 + r][column_start + 1 + k] = c


def roll_dice():
    """
        Call this function once per turn.

        :return: returns the dice roll
    """
    return random.randint(1, DICE_SIDES)


def display_map(size, a_map):
    the_grid = make_grid(size)

    for i in range(size):
        fill_grid_square(the_grid, size, i, f"{i}\n{a_map[i]}")

    for i in range(len(the_grid)):
        print(''.join(the_grid[i]))


def the_math(score, the_command_for_math):
    the_command_split = the_command_for_math.split()
    command = the_command_split[0]
    num = int(the_command_split[1])
    if command == 'add':
        return score + num
    elif command == 'sub':
        return score - num
    elif command == 'mul':
        return score * num
    else:
        return score


def jump(the_command_for_jmp):
    the_command_split = the_command_for_jmp.split()
    num = int(the_command_split[1])
    return num

if __name__ == '__main__':
    play_again = ''

    while play_again.lower() != 'no':
        the_command = ''
        the_position = 0
        the_score = 0
        jump_yes_no = True
        dice_role = 0
        size_and_seed = input("Board Size and Seed: ")
        size_and_seed_list = size_and_seed.split()
        the_size = int(size_and_seed_list[0])
        seed = int(size_and_seed_list[1])
        the_map = generate_random_map(the_size, seed)
        display_map(the_size, the_map)

        while the_command.lower() != exit_sting.lower():
            if jump_yes_no:
                dice_role = roll_dice()
                the_position = (dice_role + the_position) % the_size
            jump_yes_no = True
            the_command = the_map[the_position]
            if "nop" in the_command:
                print(f"Pos: {the_position} Score: {the_score}, instruction {the_command} Rolled: {dice_role}")
            elif "sub" in the_command or "mul" in the_command or "add" in the_command:
                the_score = the_math(the_score, the_command)
                print(f"Pos: {the_position} Score: {the_score}, instruction {the_command} Rolled: {dice_role}")
            elif "jmp" in the_command:
                jump_yes_no = False
                print(f"Pos: {the_position} Score: {the_score}, instruction {the_command} Rolled: {dice_role}")
                the_position = jump(the_command)
            else:
                pass

        print(f"Final Pos: {the_position} Final Score: {the_score}, Instruction hlt")
        play_again = input("Do you want to play again? (yes / no) ").strip()


