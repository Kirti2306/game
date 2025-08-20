import tkinter as tk
from tkinter import messagebox
import random

class TicTacToeGame:
    def __init__(self, master):
        self.master = master
        self.master.title("Tic Tac Toe")
        self.current_player = "X"
        self.board = [""] * 9
        self.scores = {"X": 0, "O": 0}
        self.player_names = {"X": "Player 1", "O": "Player 2"}
        self.difficulty = "Medium"
        self.game_mode = "PvP"

        # Create login screen
        self.create_login_screen()

    def create_login_screen(self):
        self.login_frame = tk.Frame(self.master)
        
        tk.Label(self.login_frame, text="Player 1 (X):", font=('Arial', 12)).grid(row=0, column=0, pady=5)
        self.p1_entry = tk.Entry(self.login_frame, font=('Arial', 12))
        self.p1_entry.grid(row=0, column=1, pady=5)
        
        tk.Label(self.login_frame, text="Player 2 (O):", font=('Arial', 12)).grid(row=1, column=0, pady=5)
        self.p2_entry = tk.Entry(self.login_frame, font=('Arial', 12))
        self.p2_entry.grid(row=1, column=1, pady=5)

        # Difficulty selection
        tk.Label(self.login_frame, text="Difficulty:", font=('Arial', 12)).grid(row=2, column=0, pady=5)
        self.diff_var = tk.StringVar(value="Medium")
        
        diff_frame = tk.Frame(self.login_frame)
        tk.Radiobutton(diff_frame, text="Easy", variable=self.diff_var, value="Easy", font=('Arial', 10)).pack(side=tk.LEFT, padx=5)
        tk.Radiobutton(diff_frame, text="Medium", variable=self.diff_var, value="Medium", font=('Arial', 10)).pack(side=tk.LEFT, padx=5)
        tk.Radiobutton(diff_frame, text="Hard", variable=self.diff_var, value="Hard", font=('Arial', 10)).pack(side=tk.LEFT, padx=5)
        diff_frame.grid(row=2, column=1, pady=5)

        # Game mode selection
        self.mode_var = tk.StringVar(value="PvP")
        mode_frame = tk.Frame(self.login_frame)
        tk.Radiobutton(mode_frame, text="Player vs Player", variable=self.mode_var, value="PvP", font=('Arial', 10)).pack()
        tk.Radiobutton(mode_frame, text="Player vs AI", variable=self.mode_var, value="PvAI", font=('Arial', 10)).pack()
        mode_frame.grid(row=3, columnspan=2, pady=10)

        button_frame = tk.Frame(self.login_frame)
        tk.Button(button_frame, text="Start Game", command=self.start_game, font=('Arial', 12), padx=10).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Exit", command=self.master.destroy, font=('Arial', 12), padx=10).pack(side=tk.LEFT, padx=5)
        button_frame.grid(row=4, columnspan=2, pady=10)
        
        self.login_frame.pack(pady=20)

    def start_game(self):
        p1_name = self.p1_entry.get() or "Player 1"
        p2_name = self.p2_entry.get() or "Player 2" if self.mode_var.get() == "PvP" else "AI"
        
        self.player_names = {
            "X": p1_name + " (X)", 
            "O": p2_name + " (O)"
        }
        
        self.difficulty = self.diff_var.get()
        self.game_mode = self.mode_var.get()
        
        self.login_frame.destroy()
        self.create_game_ui()

    def create_game_ui(self):
        # Larger game board
        cell_size = 100
        font_size = 40
        
        # Game board
        self.buttons = []
        for i in range(9):
            btn = tk.Button(self.master, text="", font=('Arial', font_size), 
                          width=3, height=1,
                          command=lambda i=i: self.handle_move(i))
            btn.grid(row=i//3, column=i%3, padx=5, pady=5)
            self.buttons.append(btn)

        # Score display
        self.score_var = tk.StringVar()
        self.update_score_display()
        tk.Label(self.master, textvariable=self.score_var, font=('Arial', 14)).grid(row=3, columnspan=3)

        # Turn display
        self.turn_var = tk.StringVar()
        self.update_turn_display()
        tk.Label(self.master, textvariable=self.turn_var, font=('Arial', 14)).grid(row=4, columnspan=3)

        # Difficulty display
        tk.Label(self.master, text=f"Difficulty: {self.difficulty}", font=('Arial', 12)).grid(row=5, columnspan=3)

        # Button frame for Reset and Exit
        button_frame = tk.Frame(self.master)
        tk.Button(button_frame, text="Reset Game", command=self.reset_game, font=('Arial', 12)).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Exit", command=self.master.destroy, font=('Arial', 12)).pack(side=tk.LEFT, padx=5)
        button_frame.grid(row=6, columnspan=3, pady=10)

    def handle_move(self, index):
        if self.board[index] != "" or self.check_winner():
            return

        self.make_move(index)
        
        if self.game_mode == "PvAI" and self.current_player == "O" and not self.check_winner() and "" in self.board:
            self.master.after(500, self.ai_move())

    def make_move(self, index):
        self.board[index] = self.current_player
        self.buttons[index].config(text=self.current_player)
        
        if self.check_winner():
            winner_name = self.player_names[self.current_player]
            self.scores[self.current_player] += 1
            messagebox.showinfo("Game Over", f"{winner_name} wins!")
            self.update_score_display()
            self.reset_board()
        elif "" not in self.board:
            messagebox.showinfo("Game Over", "It's a draw!")
            self.reset_board()
        else:
            self.current_player = "O" if self.current_player == "X" else "X"
            self.update_turn_display()

    def ai_move(self):
        if self.difficulty == "Easy":
            move = self.easy_ai()
        elif self.difficulty == "Medium":
            move = self.medium_ai()
        else:  # Hard
            move = self.hard_ai()
        
        self.make_move(move)

    def easy_ai(self):
        empty_cells = [i for i, cell in enumerate(self.board) if cell == ""]
        return random.choice(empty_cells)

    def medium_ai(self):
        for i in range(9):
            if self.board[i] == "":
                self.board[i] = "O"
                if self.check_winner():
                    self.board[i] = ""
                    return i
                self.board[i] = ""
        
        for i in range(9):
            if self.board[i] == "":
                self.board[i] = "X"
                if self.check_winner():
                    self.board[i] = ""
                    return i
                self.board[i] = ""
        
        return self.easy_ai()

    def hard_ai(self):
        best_score = -float('inf')
        best_move = None
        
        for i in range(9):
            if self.board[i] == "":
                self.board[i] = "O"
                score = self.minimax(self.board, False)
                self.board[i] = ""
                
                if score > best_score:
                    best_score = score
                    best_move = i
                    
        return best_move

    def minimax(self, board, is_maximizing):
        temp_board = board.copy()
        if self.check_winner(temp_board, "O"):
            return 1
        if self.check_winner(temp_board, "X"):
            return -1
        if "" not in temp_board:
            return 0
        
        if is_maximizing:
            best_score = -float('inf')
            for i in range(9):
                if temp_board[i] == "":
                    temp_board[i] = "O"
                    score = self.minimax(temp_board, False)
                    temp_board[i] = ""
                    best_score = max(score, best_score)
            return best_score
        else:
            best_score = float('inf')
            for i in range(9):
                if temp_board[i] == "":
                    temp_board[i] = "X"
                    score = self.minimax(temp_board, True)
                    temp_board[i] = ""
                    best_score = min(score, best_score)
            return best_score

    def check_winner(self, board=None, player=None):
        if board is None:
            board = self.board
        if player is None:
            player = self.current_player
            
        win_combinations = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],
            [0, 3, 6], [1, 4, 7], [2, 5, 8],
            [0, 4, 8], [2, 4, 6]
        ]
        
        for combo in win_combinations:
            if board[combo[0]] == board[combo[1]] == board[combo[2]] == player:
                return True
        return False

    def update_score_display(self):
        self.score_var.set(f"Scores: {self.player_names['X']}: {self.scores['X']} | {self.player_names['O']}: {self.scores['O']}")

    def update_turn_display(self):
        self.turn_var.set(f"Current Turn: {self.player_names[self.current_player]}")

    def reset_board(self):
        self.board = [""] * 9
        for button in self.buttons:
            button.config(text="")
        self.current_player = "X"
        self.update_turn_display()

    def reset_game(self):
        self.reset_board()
        self.scores = {"X": 0, "O": 0}
        self.update_score_display()

if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("400x550")  # Width x Height
    game = TicTacToeGame(root)
    root.mainloop()