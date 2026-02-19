#!/usr/bin/env python3

import sys

class TicTacToeAI:
    def __init__(self):
        self.HUMAN = 'O'
        self.AI = 'X'
        self.EMPTY = ' '
        
    def evaluate(self, board):
        # Check rows
        for row in range(3):
            if board[row][0] == board[row][1] == board[row][2]:
                if board[row][0] == self.AI:
                    return 10
                elif board[row][0] == self.HUMAN:
                    return -10
        
        # Check columns
        for col in range(3):
            if board[0][col] == board[1][col] == board[2][col]:
                if board[0][col] == self.AI:
                    return 10
                elif board[0][col] == self.HUMAN:
                    return -10
        
        # Check diagonals
        if board[0][0] == board[1][1] == board[2][2]:
            if board[0][0] == self.AI:
                return 10
            elif board[0][0] == self.HUMAN:
                return -10
        
        if board[0][2] == board[1][1] == board[2][0]:
            if board[0][2] == self.AI:
                return 10
            elif board[0][2] == self.HUMAN:
                return -10
        
        return 0
    
    def is_moves_left(self, board):
        for i in range(3):
            for j in range(3):
                if board[i][j] == self.EMPTY:
                    return True
        return False
    
    def minimax(self, board, depth, is_max):
        score = self.evaluate(board)
        
        # If AI wins, return higher score
        if score == 10:
            return score - depth  # Subtract depth to prioritize faster wins
        
        # If human wins, return lower score
        if score == -10:
            return score + depth  # Add depth to prioritize slower losses
        
        # If no moves left, it's a tie
        if not self.is_moves_left(board):
            return 0
        
        # Maximizer's move (AI)
        if is_max:
            best = -1000
            
            for i in range(3):
                for j in range(3):
                    if board[i][j] == self.EMPTY:
                        board[i][j] = self.AI
                        best = max(best, self.minimax(board, depth + 1, False))
                        board[i][j] = self.EMPTY  # Undo move
            
            return best
        
        # Minimizer's move (Human)
        else:
            best = 1000
            
            for i in range(3):
                for j in range(3):
                    if board[i][j] == self.EMPTY:
                        board[i][j] = self.HUMAN
                        best = min(best, self.minimax(board, depth + 1, True))
                        board[i][j] = self.EMPTY  # Undo move
            
            return best
    
    def find_best_move(self, board):
        best_val = -1000
        best_row = -1
        best_col = -1
        
        for i in range(3):
            for j in range(3):
                if board[i][j] == self.EMPTY:
                    board[i][j] = self.AI
                    move_val = self.minimax(board, 0, False)
                    board[i][j] = self.EMPTY  # Undo move
                    
                    if move_val > best_val:
                        best_row = i
                        best_col = j
                        best_val = move_val
        
        return best_row, best_col


class TicTacToe:
    def __init__(self):
        self.board = [[TicTacToeAI().EMPTY for _ in range(3)] for _ in range(3)]
        self.current_player = 'O'  # Human starts as 'O'
        self.ai = TicTacToeAI()
    
    def display_board(self):
        print("\n  === TIC TAC TOE ===")
        print("     1   2   3")
        print("   +---+---+---+")
        
        for i in range(3):
            print(f" {i + 1} | ", end="")
            for j in range(3):
                print(self.board[i][j], end="")
                if j < 2:
                    print(" | ", end="")
            print(" |")
            print("   +---+---+---+")
        print()
    
    def make_move(self, row, col, player):
        if row < 0 or row > 2 or col < 0 or col > 2:
            return False
        
        if self.board[row][col] != self.ai.EMPTY:
            return False
        
        self.board[row][col] = player
        return True
    
    def check_win(self, player):
        # Check rows
        for i in range(3):
            if (self.board[i][0] == player and 
                self.board[i][1] == player and 
                self.board[i][2] == player):
                return True
        
        # Check columns
        for i in range(3):
            if (self.board[0][i] == player and 
                self.board[1][i] == player and 
                self.board[2][i] == player):
                return True
        
        # Check diagonals
        if (self.board[0][0] == player and 
            self.board[1][1] == player and 
            self.board[2][2] == player):
            return True
        
        if (self.board[0][2] == player and 
            self.board[1][1] == player and 
            self.board[2][0] == player):
            return True
        
        return False
    
    def is_board_full(self):
        for i in range(3):
            for j in range(3):
                if self.board[i][j] == self.ai.EMPTY:
                    return False
        return True
    
    def get_human_move(self):
        while True:
            try:
                print("Your turn (O)! Enter row and column (1-3): ", end="")
                user_input = input().strip()
                
                if not user_input:
                    print("[ERROR] No input provided. Please enter two numbers (e.g., 1 2)")
                    continue
                
                parts = user_input.split()
                if len(parts) != 2:
                    print("[ERROR] Invalid input format. Please enter two numbers separated by space (e.g., 1 2)")
                    continue
                
                row, col = map(int, parts)
                
                if row < 1 or row > 3 or col < 1 or col > 3:
                    print("[ERROR] Numbers must be between 1 and 3. Please try again.")
                    continue
                
                actual_row = row - 1
                actual_col = col - 1
                
                if self.board[actual_row][actual_col] != self.ai.EMPTY:
                    print(f"[ERROR] Cell ({row}, {col}) is already occupied. Choose another cell.")
                    continue
                
                return actual_row, actual_col
                
            except ValueError:
                print("[ERROR] Invalid input format. Please enter two numbers separated by space (e.g., 1 2)")
                continue
    
    def play_game(self):
        print("\n+==========================================+")
        print("|   TIC TAC TOE - AI CHALLENGE            |")
        print("|                                          |")
        print("|   You: O  |  AI: X                      |")
        print("|   Can you beat the unbeatable AI?       |")
        print("+==========================================+")
        print("\n[INFO] Instructions:")
        print("   - Enter row and column as two numbers (1-3)")
        print("   - Example: Type '1 2' and press Enter")
        print("   - Row first, then column\n")
        
        self.display_board()
        
        while True:
            print("========================================")
            
            # Human's turn
            human_move = self.get_human_move()
            h_row, h_col = human_move
            
            self.make_move(h_row, h_col, self.ai.HUMAN)
            print(f"\n[OK] You played: ({h_row + 1}, {h_col + 1})")
            self.display_board()
            
            # Check if human won
            if self.check_win(self.ai.HUMAN):
                print("\n+==========================================+")
                print("|   CONGRATULATIONS! YOU WON!              |")
                print("|   (This shouldn't happen...)             |")
                print("+==========================================+\n")
                break
            
            # Check for tie
            if self.is_board_full():
                print("\n+==========================================+")
                print("|   IT'S A TIE! WELL PLAYED!               |")
                print("+==========================================+\n")
                break
            
            # AI's turn
            print("========================================")
            print("[AI] Thinking...")
            
            ai_row, ai_col = self.ai.find_best_move(self.board)
            
            if ai_row == -1 or ai_col == -1:
                print("\n[FATAL] AI failed to make a move!")
                break
            
            self.make_move(ai_row, ai_col, self.ai.AI)
            print(f"[AI] AI played: ({ai_row + 1}, {ai_col + 1})")
            self.display_board()
            
            # Check if AI won
            if self.check_win(self.ai.AI):
                print("\n+==========================================+")
                print("|   AI WINS! BETTER LUCK NEXT TIME!        |")
                print("+==========================================+\n")
                break
            
            # Check for tie again
            if self.is_board_full():
                print("\n+==========================================+")
                print("|   IT'S A TIE! WELL PLAYED!               |")
                print("+==========================================+\n")
                break
        
        print("Thanks for playing!\n")


def main():
    game = TicTacToe()
    game.play_game()


if __name__ == "__main__":
    main()