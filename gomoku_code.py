"""Gomoku starter code
You should complete every incomplete function,
and add more functions and variables as needed.

Note that incomplete functions have 'pass' as the first statement:
pass is a Python keyword; it is a statement that does nothing.
This is a placeholder that you should remove once you modify the function.

Author(s): Michael Guerzhoy with tests contributed by Siavash Kazemian.  Last modified: Oct. 19, 2026
"""

def is_empty(board):
    for i in range(len(board)):
        for j in range(len(board[0])):
            if board[i][j] != " ":
                return False
    return True
    
def is_bounded(board, y_end, x_end, length, d_y, d_x):

    y_start = y_end - (length - 1) * d_y
    x_start = x_end - (length - 1) * d_x

    start_bounded = False
    end_bounded = False

    # Check for edge of board
    if (y_start - d_y < 0 or y_start - d_y >= len(board) or x_start - d_x < 0 or x_start - d_x >= len(board[0])):
        start_bounded = True

    if (y_end + d_y < 0 or y_end + d_y >= len(board) or x_end + d_x < 0 or x_end + d_x >= len(board[0])):
        end_bounded = True

    # Check for empty spaces at the ends of the sequence
    if not start_bounded:
        if board[y_start - d_y][x_start - d_x] == " ":
            start_bounded = False
        else:
            start_bounded = True

    if not end_bounded:
        if board[y_end + d_y][x_end + d_x] == " ":
            end_bounded = False
        else:
            end_bounded = True

    # Determine sequence classification
    if start_bounded and end_bounded:
        return "CLOSED"
    elif not start_bounded and not end_bounded:
        return "OPEN"
    else:
        return "SEMIOPEN"
    
def detect_row(board, col, y_start, x_start, length, d_y, d_x):
    open_seq_count, semi_open_seq_count = 0, 0

    i = 0
    while True:
        y = y_start + i * d_y
        x = x_start + i * d_x

        # Check if the current position is within bounds
        if (y < 0 or y >= len(board) or x < 0 or x >= len(board[0])):
            break

        if board[y][x] == col:

            track_length = True

            # Check the sequence length and if it matches with desired length
            for j in range(length):
                track_y = y + j * d_y
                track_x = x + j * d_x

                if (track_y < 0 or track_y >= len(board) or track_x < 0 or track_x >= len(board[0]) or board[track_y][track_x] != col):
                    track_length = False
                    break

            if track_length:

                y_end = y + (length - 1) * d_y
                x_end = x + (length - 1) * d_x

                # Check if the sequence extends before start
                before_y = y - d_y
                before_x = x - d_x

                if (0 <= before_y < len(board) and 0 <= before_x < len(board[0])):

                    if board[before_y][before_x] == col:
                        track_length = False

                # Check if the sequence extends beyond its end
                after_y = y_end + d_y
                after_x = x_end + d_x

                if (0 <= after_y and after_y < len(board) and 0 <= after_x and after_x < len(board[0])):

                    if board[after_y][after_x] == col:
                        track_length = False

                # Only count sequences of exactly the desired length
                if track_length:
                    bounded_class = is_bounded(board, y + (length - 1) * d_y, x + (length - 1) * d_x, length, d_y, d_x)
                    if bounded_class == "OPEN":
                        open_seq_count += 1
                    if bounded_class == "SEMIOPEN":
                        semi_open_seq_count += 1

                i += length  # Skip the length of the sequence to avoid double counting
                continue

        i += 1


    return open_seq_count, semi_open_seq_count
    
def detect_rows(board, col, length):
    open_seq_count, semi_open_seq_count = 0, 0

    # checking all columns
    for i in range(len(board[0])):
        seq_data = detect_row(board, col, 0, i, length, 1, 0)
        open_seq_count += seq_data[0]
        semi_open_seq_count += seq_data[1]
               
    # checking all rows
    for i in range(len(board)):
        seq_data = detect_row(board, col, i, 0, length, 0, 1)
        open_seq_count += seq_data[0]
        semi_open_seq_count += seq_data[1]

    # checking all diagonals (top-left to bottom-right)
    for i in range(len(board)):
        seq_data = detect_row(board, col, i, 0, length, 1, 1)
        open_seq_count += seq_data[0]
        semi_open_seq_count += seq_data[1]

    for i in range(len(board[0])):
        seq_data = detect_row(board, col, 0, i+1, length, 1, 1)
        open_seq_count += seq_data[0]
        semi_open_seq_count += seq_data[1]

    # checking all diagonals (bottom-left to top-right)
    for i in range(len(board)):
        seq_data = detect_row(board, col, i, len(board[0]) - 1, length, 1, -1)
        open_seq_count += seq_data[0]
        semi_open_seq_count += seq_data[1]

    for i in range(len(board[0]) - 1):
        seq_data = detect_row(board, col, 0, i, length, 1, -1)
        open_seq_count += seq_data[0]
        semi_open_seq_count += seq_data[1]



    return open_seq_count, semi_open_seq_count
    
def search_max(board):

    empty_box_coord = []
    for i in range(len(board)):
        for j in range(len(board[0])):
            if board[i][j] == " ":
                empty_box_coord.append((i, j))
                

    coord_that_gives_max_score = (0, 0)
    max_score = float("-inf")
    fake_score= 0
    
    for i in range(len(empty_box_coord)):

        # Create a hypothetical board to simulate the move
        hypothetical_board = []
        for row in range(len(board)):
            hypothetical_board.append(board[row][:]) 
            
        hypothetical_board[empty_box_coord[i][0]][empty_box_coord[i][1]] = "b"
        fake_score = score(hypothetical_board)
        if fake_score > max_score:
            max_score = fake_score
            coord_that_gives_max_score = empty_box_coord[i]

    move_y = coord_that_gives_max_score[0]        
    move_x = coord_that_gives_max_score[1] 


    return move_y, move_x
    
def score(board):
    MAX_SCORE = 100000
    
    open_b = {}
    semi_open_b = {}
    open_w = {}
    semi_open_w = {}
    
    for i in range(2, 6):
        open_b[i], semi_open_b[i] = detect_rows(board, "b", i)
        open_w[i], semi_open_w[i] = detect_rows(board, "w", i)
        
    
    if open_b[5] >= 1 or semi_open_b[5] >= 1:
        return MAX_SCORE
    
    elif open_w[5] >= 1 or semi_open_w[5] >= 1:
        return -MAX_SCORE
        
    return (-10000 * (open_w[4] + semi_open_w[4])+ 
            500  * open_b[4]                     + 
            50   * semi_open_b[4]                + 
            -100  * open_w[3]                    + 
            -30   * semi_open_w[3]               + 
            50   * open_b[3]                     + 
            10   * semi_open_b[3]                +  
            open_b[2] + semi_open_b[2] - open_w[2] - semi_open_w[2])
    
def is_win(board):

    detect_b = detect_rows(board, "b", 5)
    detect_w = detect_rows(board, "w", 5)

    if detect_b[0] >= 1 or detect_b[1] >= 1:
        return "Black won"
    elif detect_w[0] >= 1 or detect_w[1] >= 1:
        return "White won"
    
    for row in board:
        for box in row:
            if box == " ":
                return "Continue playing"

    return "Draw"

def print_board(board):
    
    s = "*"
    for i in range(len(board[0])-1):
        s += str(i%10) + "|"
    s += str((len(board[0])-1)%10)
    s += "*\n"
    
    for i in range(len(board)):
        s += str(i%10)
        for j in range(len(board[0])-1):
            s += str(board[i][j]) + "|"
        s += str(board[i][len(board[0])-1]) 
    
        s += "*\n"
    s += (len(board[0])*2 + 1)*"*"
    
    print(s)

def make_empty_board(sz):
    board = []
    for i in range(sz):
        board.append([" "]*sz)
    return board

def analysis(board):
    for c, full_name in [["b", "Black"], ["w", "White"]]:
        print("%s stones" % (full_name))
        for i in range(2, 6):
            open, semi_open = detect_rows(board, c, i);
            print("Open rows of length %d: %d" % (i, open))
            print("Semi-open rows of length %d: %d" % (i, semi_open))
    
def play_gomoku(board_size):
    board = make_empty_board(board_size)
    board_height = len(board)
    board_width = len(board[0])
    
    while True:
        print_board(board)
        if is_empty(board):
            move_y = board_height // 2
            move_x = board_width // 2
        else:
            move_y, move_x = search_max(board)
            
        print("Computer move: (%d, %d)" % (move_y, move_x))
        board[move_y][move_x] = "b"
        print_board(board)
        analysis(board)
        
        game_res = is_win(board)
        if game_res in ["White won", "Black won", "Draw"]:
            return game_res
        
        print("Your move:")
        move_y = int(input("y coord: "))
        move_x = int(input("x coord: "))
        board[move_y][move_x] = "w"
        print_board(board)
        analysis(board)
        
        game_res = is_win(board)
        if game_res in ["White won", "Black won", "Draw"]:
            return game_res

def put_seq_on_board(board, y, x, d_y, d_x, length, col):
    for i in range(length):
        board[y][x] = col        
        y += d_y
        x += d_x

def test_is_empty():
    board  = make_empty_board(8)
    if is_empty(board):
        print("TEST CASE for is_empty PASSED")
    else:
        print("TEST CASE for is_empty FAILED")

def test_is_bounded():
    board = make_empty_board(8)
    x = 5; y = 1; d_x = 0; d_y = 1; length = 3
    put_seq_on_board(board, y, x, d_y, d_x, length, "w")
    print_board(board)
    
    y_end = 3
    x_end = 5

    if is_bounded(board, y_end, x_end, length, d_y, d_x) == 'OPEN':
        print("TEST CASE for is_bounded PASSED")
    else:
        print("TEST CASE for is_bounded FAILED")

def test_detect_row():
    board = make_empty_board(8)
    x = 5; y = 1; d_x = 0; d_y = 1; length = 3
    put_seq_on_board(board, y, x, d_y, d_x, length, "w")
    print_board(board)
    if detect_row(board, "w", 0,x,length,d_y,d_x) == (1,0):
        print("TEST CASE for detect_row PASSED")
    else:
        print("TEST CASE for detect_row FAILED")

def test_detect_rows():
    board = make_empty_board(8)
    x = 5; y = 1; d_x = 0; d_y = 1; length = 3; col = 'w'
    put_seq_on_board(board, y, x, d_y, d_x, length, "w")
    print_board(board)
    if detect_rows(board, col,length) == (1,0):
        print("TEST CASE for detect_rows PASSED")
    else:
        print("TEST CASE for detect_rows FAILED")

def test_search_max():
    board = make_empty_board(8)
    x = 5; y = 0; d_x = 0; d_y = 1; length = 4; col = 'w'
    put_seq_on_board(board, y, x, d_y, d_x, length, col)
    x = 6; y = 0; d_x = 0; d_y = 1; length = 4; col = 'b'
    put_seq_on_board(board, y, x, d_y, d_x, length, col)
    print_board(board)
    if search_max(board) == (4,6):
        print("TEST CASE for search_max PASSED")
    else:
        print("TEST CASE for search_max FAILED")

def easy_testset_for_main_functions():
    test_is_empty()
    test_is_bounded()
    test_detect_row()
    test_detect_rows()
    test_search_max()

def some_tests():
    board = make_empty_board(8)

    board[0][5] = "w"
    board[0][6] = "b"
    y = 5; x = 2; d_x = 0; d_y = 1; length = 3
    put_seq_on_board(board, y, x, d_y, d_x, length, "w")
    print_board(board)
    analysis(board)
    
    # Expected output:
    #       *0|1|2|3|4|5|6|7*
    #       0 | | | | |w|b| *
    #       1 | | | | | | | *
    #       2 | | | | | | | *
    #       3 | | | | | | | *
    #       4 | | | | | | | *
    #       5 | |w| | | | | *
    #       6 | |w| | | | | *
    #       7 | |w| | | | | *
    #       *****************
    #       Black stones:
    #       Open rows of length 2: 0
    #       Semi-open rows of length 2: 0
    #       Open rows of length 3: 0
    #       Semi-open rows of length 3: 0
    #       Open rows of length 4: 0
    #       Semi-open rows of length 4: 0
    #       Open rows of length 5: 0
    #       Semi-open rows of length 5: 0
    #       White stones:
    #       Open rows of length 2: 0
    #       Semi-open rows of length 2: 0
    #       Open rows of length 3: 0
    #       Semi-open rows of length 3: 1
    #       Open rows of length 4: 0
    #       Semi-open rows of length 4: 0
    #       Open rows of length 5: 0
    #       Semi-open rows of length 5: 0
    
    y = 3; x = 5; d_x = -1; d_y = 1; length = 2
    
    put_seq_on_board(board, y, x, d_y, d_x, length, "b")
    print_board(board)
    analysis(board)
    
    # Expected output:
    #        *0|1|2|3|4|5|6|7*
    #        0 | | | | |w|b| *
    #        1 | | | | | | | *
    #        2 | | | | | | | *
    #        3 | | | | |b| | *
    #        4 | | | |b| | | *
    #        5 | |w| | | | | *
    #        6 | |w| | | | | *
    #        7 | |w| | | | | *
    #        *****************
    #
    #         Black stones:
    #         Open rows of length 2: 1
    #         Semi-open rows of length 2: 0
    #         Open rows of length 3: 0
    #         Semi-open rows of length 3: 0
    #         Open rows of length 4: 0
    #         Semi-open rows of length 4: 0
    #         Open rows of length 5: 0
    #         Semi-open rows of length 5: 0
    #         White stones:
    #         Open rows of length 2: 0
    #         Semi-open rows of length 2: 0
    #         Open rows of length 3: 0
    #         Semi-open rows of length 3: 1
    #         Open rows of length 4: 0
    #         Semi-open rows of length 4: 0
    #         Open rows of length 5: 0
    #         Semi-open rows of length 5: 0
    #     
    
    y = 5; x = 3; d_x = -1; d_y = 1; length = 1
    put_seq_on_board(board, y, x, d_y, d_x, length, "b")
    print_board(board)
    analysis(board)
    
    #        Expected output:
    #           *0|1|2|3|4|5|6|7*
    #           0 | | | | |w|b| *
    #           1 | | | | | | | *
    #           2 | | | | | | | *
    #           3 | | | | |b| | *
    #           4 | | | |b| | | *
    #           5 | |w|b| | | | *
    #           6 | |w| | | | | *
    #           7 | |w| | | | | *
    #           *****************
    #        
    #        
    #        Black stones:
    #        Open rows of length 2: 0
    #        Semi-open rows of length 2: 0
    #        Open rows of length 3: 0
    #        Semi-open rows of length 3: 1
    #        Open rows of length 4: 0
    #        Semi-open rows of length 4: 0
    #        Open rows of length 5: 0
    #        Semi-open rows of length 5: 0
    #        White stones:
    #        Open rows of length 2: 0
    #        Semi-open rows of length 2: 0
    #        Open rows of length 3: 0
    #        Semi-open rows of length 3: 1
    #        Open rows of length 4: 0
    #        Semi-open rows of length 4: 0
    #        Open rows of length 5: 0
    #        Semi-open rows of length 5: 0

if __name__ == '__main__':
    play_gomoku(8)
    
