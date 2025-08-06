"""
Tic Tac Toe Player
"""

import copy

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    x_count = 0
    o_count = 0
    for row in range(3):
        for col in range(3):
            if board[row][col] and board[row][col] == X:
                x_count += 1
            elif board[row][col] == O:
                o_count += 1
    if x_count == o_count:
        return X
    else:
        return O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    available = set()
    for row in range(3):
        for col in range(3):
            if board[row][col] == EMPTY:
                available.add((row, col))

    return available


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    if (not action 
        or not isinstance(action, tuple)
        or action[0] < 0 
        or action[0] > 2 
        or action[1] < 0 
        or action[1] > 2
            or board[action[0]][action[1]] != EMPTY):
        raise RuntimeError('Action is invalid')
    
    new_board = copy.deepcopy(board)

    move = player(board)
    new_board[action[0]][action[1]] = move
    return new_board
    

def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] and board[i][0] != EMPTY:
            return board[i][0]
        
        if board[0][i] == board[1][i] == board[2][i] and board[0][i] != EMPTY:
            return board[0][i]

    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != EMPTY:
        return board[0][0]
    
    if board[2][0] == board[1][1] == board[0][2] and board[2][0] != EMPTY:
        return board[2][0]
    
    return None
        

def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    if winner(board):
        return True
    
    for row in range(3):
        for col in range(3):
            if board[row][col] == EMPTY:
                return False
    return True


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    winner_ = winner(board)
    if winner_ == X:
        return 1
    if winner_ == O:
        return -1
    return 0


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    if terminal(board):
        return None
    
    best_action = None
    cur_player = player(board)

    '''
    Get the opponent's next optimal move by calculating utilities
    after completing the game with the next move
    '''
    alpha = float('-inf')
    beta = float('inf')
    if cur_player == X:
        best_value = float('-inf')
        for action in actions(board):
            min_value = minValue(result(board, action), alpha, beta)
            if min_value > best_value:
                best_value = min_value
                best_action = action
                # Alpha-beta pruning
                alpha = max(alpha, best_value)
                if alpha >= beta:
                    break
        return best_action
    else:
        best_value = float('inf')
        for action in actions(board):
            max_value = maxValue(result(board, action), alpha, beta)
            if max_value < best_value:
                best_value = max_value
                best_action = action
                # Alpha-beta pruning
                beta = min(beta, best_value)
                if alpha >= beta:
                    break
        return best_action


def maxValue(board, alpha, beta):
    if terminal(board):
        return utility(board)
    best_value = float('-inf')
    for action in actions(board):
        best_value = max(best_value, minValue(result(board, action), alpha, beta))
        # Alpha-beta pruning
        alpha = max(alpha, best_value)
        if alpha >= beta:
            break
    return best_value


def minValue(board, alpha, beta):
    if terminal(board):
        return utility(board)
    best_value = float('inf')
    for action in actions(board):
        best_value = min(best_value, maxValue(result(board, action), alpha, beta))
        # Alpha-beta pruning
        beta = min(beta, best_value)
        if alpha >= beta:
            break
    return best_value
