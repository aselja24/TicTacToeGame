from customtkinter import *
from PIL import Image, ImageTk


class TicTacToeGame:
    def __init__(self, size=3):
        self.size = size
        self.board = [""] * (size * size)
        self.current_player = "X"
        self.max_depth = 3

    def make_move(self, index, player):
        """Проверяем, можно ли сделать ход, и выполняем его"""
        if self.board[index] == "":
            self.board[index] = player
            return True
        return False

    def check_winner(self):
        """Проверяем победителя"""
        for i in range(self.size):
            # Проверяем строки и столбцы
            if all(self.board[i * self.size + j] == "X" for j in range(self.size)):
                return "X"
            if all(self.board[i * self.size + j] == "O" for j in range(self.size)):
                return "O"
            if all(self.board[j * self.size + i] == "X" for j in range(self.size)):
                return "X"
            if all(self.board[j * self.size + i] == "O" for j in range(self.size)):
                return "O"

        # Проверяем диагонали
        if all(self.board[i * (self.size + 1)] == "X" for i in range(self.size)):
            return "X"
        if all(self.board[i * (self.size + 1)] == "O" for i in range(self.size)):
            return "O"
        if all(self.board[(i + 1) * (self.size - 1)] == "X" for i in range(self.size)):
            return "X"
        if all(self.board[(i + 1) * (self.size - 1)] == "O" for i in range(self.size)):
            return "O"

        if "" not in self.board:
            return "Draw"
        
        return None

    def minimax(self, is_maximizing, depth):
        """Minimax алгоритм с ограничением глубины"""
        winner = self.check_winner()
        if winner == "X":
            return -10
        if winner == "O":
            return 10
        if winner == "Draw" or depth == 0:
            return 0

        if is_maximizing:
            best_score = -float("inf")
            for i in range(len(self.board)):
                if self.board[i] == "":
                    self.board[i] = "O"
                    score = self.minimax(False, depth - 1)
                    self.board[i] = ""
                    best_score = max(score, best_score)
            return best_score
        else:
            best_score = float("inf")
            for i in range(len(self.board)):
                if self.board[i] == "":
                    self.board[i] = "X"
                    score = self.minimax(True, depth - 1)
                    self.board[i] = ""
                    best_score = min(score, best_score)
            return best_score

    def best_move(self):
        """Определяем лучший ход для компьютера"""
        best_score = -float("inf")
        move = -1
        for i in range(len(self.board)):
            if self.board[i] == "":
                self.board[i] = "O"
                score = self.minimax(False, 3)
                self.board[i] = ""
                if score > best_score:
                    best_score = score
                    move = i
        return move
    
     


class TicTacToeApp(CTk):
    def __init__(self):
        super().__init__()
        self.geometry("377x719")
        self.title("Tic Tac Toe")
        self.game = None
        self.mode = "PvP"
        self.size = 3
        self._fg_color = "#1A1B1F"

        self.main_frame = CTkFrame(self, fg_color="#1A1B1F")
        self.main_frame.pack(fill="both", expand=True)


        self.create_welcome_page()

    def create_welcome_page(self):
        self.welcome_page = CTkFrame(self.main_frame, fg_color="#1A1B1F")
        self.welcome_page.pack(fill="both", expand=True)

        LOGO_path = r"/Users/asel/Documents/python/kurs/LOGO.png"
        LOGO_image = CTkImage(Image.open(LOGO_path), size=(165.05, 25.89))
        label_with_LOGO = CTkLabel(self.welcome_page, image=LOGO_image, text="")
        label_with_LOGO.place(relx=0.5, rely=0.4, anchor="center")

        CTkLabel(
            self.welcome_page, 
            text="Welcome to", 
            font=("Poppins Bold", 40), 
            text_color="#FFFFFF"
        ).place(x=65, y=200)
         
        CTkLabel(
            self.welcome_page, 
            text="the game for strategic geniuses and", 
            font=("Poppins Light", 14), 
            text_color="#FFFFFF"
        ).place(relx=0.5, rely=0.46, anchor="center")

        CTkLabel(
            self.welcome_page, 
            text="accidental champions!", 
            font=("Poppins Light", 14), 
            text_color="#FFFFFF"
        ).place(relx=0.5, rely=0.49, anchor="center")

        CTkButton(
            self.welcome_page, 
            text="Старт",
            fg_color="#3A50FD",
            corner_radius=25,
            width=135,
            height=42, 
            command=self.switch_to_mode_selection,
            font=("Poppins ExtraBold", 20)
        ).place(x=120, y=380)

        image_path = r"/Users/asel/Documents/python/kurs/O.png"  # Замените <имя_пользователя> на ваше имя
        photo_image = CTkImage(Image.open(image_path), size=(210, 210))  # Размер изображения
        label_with_image = CTkLabel(self.welcome_page, image=photo_image, text="")
        label_with_image.place(relx=0.2, rely=0.90, anchor="center")

        image_2_path = r"/Users/asel/Documents/python/kurs/X.png"
        photo_2_image = CTkImage(Image.open(image_2_path), size=(250, 250))
        label_with_image_2 = CTkLabel(self.welcome_page, image=photo_2_image, text="")
        label_with_image_2.place(relx=0.90, rely=0.1, anchor="center")



    def switch_to_mode_selection(self):
        self.welcome_page.pack_forget()
        self.create_mode_selection_page()

    # Создание страницы выбора режима и размера
    def create_mode_selection_page(self):
        self.selection_page = CTkFrame(self.main_frame, fg_color="#1A1B1F")
        self.selection_page.pack(fill="both", expand=True)

        label = CTkLabel(
            self.selection_page, text="Выберите режим и размер", font=("Poppins Bold", 20), text_color="#FFFFFF"
        )
        label.pack(pady=20)

        # Выбор размера
        CTkButton(
            self.selection_page, text="3x3", command=lambda: self.set_size(3),
            font=("Poppins Bold", 14)
        ).pack(pady=5)
        CTkButton(
            self.selection_page, text="5x5", command=lambda: self.set_size(5),
            font=("Poppins Bold", 14)
        ).pack(pady=5)

        # Режим выбора
        CTkButton(
            self.selection_page,
            text="Игрок против компьютера",
            command=lambda: self.switch_to_game("PvC"),
            font=("Poppins Bold", 14)
        ).pack(pady=5)

        CTkButton(
            self.selection_page,
            text="2 игрока",
            command=lambda: self.switch_to_game("PvP"),
            font=("Poppins Bold", 14)
        ).pack(pady=5)

    def set_size(self, size):
        self.size = int(size)

    def switch_to_game(self, mode):
        self.mode = mode
        self.selection_page.pack_forget()
        self.create_game_page()



    # Главная страница игры
    def create_game_page(self):
        self.game = TicTacToeGame(self.size)
        self.game_page = CTkFrame(self.main_frame, fg_color="#1A1B1F")
        self.game_page.pack(fill="both", expand=True)

        self.buttons = []
        for i in range(len(self.game.board)):
            button = CTkButton(
                self.game_page,
                text="",
                width=60,
                height=60,
                font=("Poppins Bold", 14),
                command=lambda index=i: self.player_move(index),
            )
            button.grid(row=i // self.size, column=i % self.size, padx=5, pady=5)
            self.buttons.append(button)

    def player_move(self, index):
        if self.game.board[index] == "":
            if self.mode == "PvP":
                self.game.make_move(index, self.game.current_player)
                self.update_board()
                if self.game.check_winner():
                    self.end_game(self.game.check_winner())
                else:
                    self.game.current_player = "O" if self.game.current_player == "X" else "X"
            elif self.mode == "PvC":
                if self.game.make_move(index, "X"):
                    self.update_board()
                    if self.game.check_winner():
                        self.end_game(self.game.check_winner())
                    else:
                        self.computer_move()

    def computer_move(self):
        move = self.game.best_move()
        if move != -1:
            self.game.make_move(move, "O")
            self.update_board()
            if self.game.check_winner():
                self.end_game(self.game.check_winner())

    def update_board(self):
        for i in range(len(self.buttons)):
            self.buttons[i].configure(text=self.game.board[i])

    def end_game(self, winner):
        CTkLabel(
            self.game_page, text=f"Game Over! Winner: {winner}", font=("Poppins Bold", 18), text_color="#FFFFFF"
        ).grid(row=self.size + 1, column=0, columnspan=self.size)


if __name__ == "__main__":
    app = TicTacToeApp()
    app.mainloop()
