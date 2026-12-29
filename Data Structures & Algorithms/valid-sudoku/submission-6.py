class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        '''
            9x9 sudoku board board
            board is valid if following rules are followed
            row --> 1 - 9 without duplicates
            column --> 1 - 9 without duplicates
            each of the nine 3x3 subboxes is 1-9 without duplicates
            true if the sudoku board is valie else false


            set for each
            box set
            row set
            col set
            for ease of check for duplicates
            

        '''
        ROWS, COLS = len(board), len(board[0])
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set)


        for r in range(9):
            for c in range(9):
                val = board[r][c]

                box = (r // 3) * 3 + (c // 3)
                if board[r][c] == ".":
                    continue
                #checks if weve already encountered the set value in the row col or box
                if val in rows[r] or val in cols[c] or val in boxes[box]:
                    return False
                rows[r].add(val)
                cols[c].add(val)
                boxes[box].add(val)
        return True
                
                

                


        