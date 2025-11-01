from random import choice
from typing import List, Optional
from itertools import combinations


winning_options = [
    [0, 1, 2],
    [3, 4, 5],
    [6, 7, 8],
    [0, 3, 6],
    [1, 4, 7],
    [2, 5, 8],
    [0, 4, 8],
    [2, 4, 6],
]

play_as = "X"


def get_board_summary(board: List[Optional[int]]) -> tuple[List[str], List]:
    none_posx = [i for i in range(9) if board[i] == " "]
    com_posx = [i for i in range(9) if board[i] == play_as]
    opp_posx = [i for i in range(9) if i not in com_posx + none_posx]
    return none_posx, com_posx, opp_posx


def get_next(player_posx: List[int], board: List[Optional[int]]) -> int:
    angle_posx = set()
    other_posix = set()
    for p in player_posx:
        for opt in winning_options:
            if p in opt:
                opt_copy = opt.copy()
                opt_copy.remove(p)
                for i in opt_copy:
                    if board[i] == " ":
                        if i in [0, 2, 4, 6, 8]:
                            angle_posx.update({i})
                        else:
                            other_posix.update({i})
    return choice(list(angle_posx)) if angle_posx else choice(list(other_posix))


def check_diagonal_lock(board: List[Optional[int]]) -> int | None:
    _, com_posx, opp_posx = get_board_summary(board)
    opp_1 = [0, 8]
    opp_2 = [2, 6]
    best_posx = [1, 3, 5, 7]
    if com_posx == [4] and opp_posx in [sorted(opp_1), sorted(opp_2)]:
        return choice(best_posx)
    return None


def get_winning_next(player_posx: List[int], board: List[Optional[int]]) -> int | None:
    player_posx_combinations = list(combinations(sorted(player_posx), 2))
    for p in player_posx_combinations:
        for opt in winning_options:
            if all(x in opt for x in p):
                c = list(set(opt) - set(p))[0]
                if board[c] == " ":
                    return c
    return None


def play(board: List[Optional[int]]):
    avail_posx, com_posx, opp_posx = get_board_summary(board)
    if len(avail_posx) >= 8:
        p = [0, 2, 4, 6, 8]
        if len(avail_posx) == 9:
            return choice(p)
        p.remove(opp_posx[0])
        return choice(p)

    if len(opp_posx) == 2 and len(com_posx) == 1:
        c = check_diagonal_lock(board)
        if c:
            return c

    if len(com_posx) >= 2:
        c = get_winning_next(com_posx, board)
        if c:
            return c
        else:
            if len(opp_posx) >= 2:
                opp_win_next = get_winning_next(opp_posx, board)
                if opp_win_next:
                    return opp_win_next
        return get_next(com_posx, board)

    elif len(opp_posx) >= 2:
        opp_win_next = get_winning_next(opp_posx, board)
        if opp_win_next:
            return opp_win_next
        return get_next(com_posx, board)

    if not avail_posx:
        raise Exception("Board full")
    return get_next(com_posx, board)


def validate_position(posx, board):
    try:
        if board[posx] == " ":
            return True
    except IndexError:
        pass
    return False


def is_winner(board, current_player):
    player_posx = [i for i in range(9) if board[i] == current_player]
    player_posx_combinations = list(combinations(sorted(player_posx), 3))
    for posx in player_posx_combinations:
        if sorted(list(posx)) in winning_options:
            return True
    return False


if __name__ == "__main__":
    board = [" "] * 9
    curr_player = "X"
    played = 0

    while True:
        if curr_player == "X":
            posx = play(board)
        else:
            while True:
                try:
                    posx = int(input("Select position to play: "))
                    if posx not in range(9):
                        raise ValueError
                    break
                except Exception:
                    print(
                        "Invalid input. Please enter any of the available positons: "
                        f"{[i for i in range(9) if board[i] is None]}"
                    )

        if not validate_position(posx, board):
            print("Position occupied")
            continue

        print(
            f"{'Computer' if curr_player == 'X' else 'Player'} plays {curr_player} in {posx}"
        )

        board[posx] = curr_player
        print(f"""
         _________________
        |     |     |     |
        |  {board[0]}  |  {board[1]}  |  {board[2]}  |
        |_____|_____|_____|
        |     |     |     |    
        |  {board[3]}  |  {board[4]}  |  {board[5]}  |
        |_____|_____|_____|
        |     |     |     |
        |  {board[6]}  |  {board[7]}  |  {board[8]}  |
        |_____|_____|_____|     

    """)

        played += 1
        if played == len(board):
            print("Its a tie! 😒")
            break

        if played >= 5:
            if is_winner(board, curr_player):
                if curr_player == "X":
                    print("🤖 Computer wins! 🥳")
                else:
                    print("😍 Player wins! 🥳")
                break

        curr_player = "X" if curr_player == "O" else "O"
