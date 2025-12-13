def queen_attack(white_queen,black_queen):
    white_row,white_column = white_queen
    black_row,black_column = black_queen

    if white_row == black_row:
        return True
    elif white_column == black_column:
        return True
    elif (white_column + white_row) == (black_column + black_row):
        return True
    elif (white_row - white_column) == (black_row - black_column):
        return True
    else:
        return False
    
black = (3,2)
white = (6,6)
print(queen_attack(white,black))