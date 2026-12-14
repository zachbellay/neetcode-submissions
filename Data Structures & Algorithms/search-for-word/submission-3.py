class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS = len(board)
        COLS = len(board[0])

        def _is_substring(word, s):
            try:
                return word.index(s) == 0
            except ValueError:
                pass
            return False
        
        def _exist(i, j, s, visited):
            c = board[i][j]
            ss = s+c

            if (i,j) in visited:
                return False

            if ss == word:
                return True
            if _is_substring(word, ss):
                if i - 1 >= 0: # up
                    up = _exist(i-1, j, ss, visited + ((i,j),))
                else:
                    up = False
                
                if i + 1 < ROWS: # down
                    down = _exist(i+1, j, ss, visited + ((i,j),))
                else:
                    down = False
                if j - 1 >= 0: # left
                    left = _exist(i, j-1, ss, visited + ((i,j),))
                else:
                    left = False

                if j+1 < COLS: # right
                    right = _exist(i, j+1, ss, visited + ((i,j),))
                else:
                    right = False

                return up or down or left or right
            else:
                return False
            
            # get the valid positions and dispatcn and add
            # base condition

        for i in range(ROWS):
            for j in range(COLS):
                if _exist(i,j,'',()):
                    return True
        return False