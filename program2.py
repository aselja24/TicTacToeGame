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
        best_score = -float("inf")
        move = -1
        for i in range(len(self.board)):
            if self.board[i] == "":
                self.board[i] = "O"
                score = self.minimax(False, self.max_depth)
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

        back_path = r"/Users/asel/Documents/python/kurs/Group 14.png"
        back_image = CTkImage(Image.open(back_path), size=(337, 559))
        label_with_back = CTkLabel(self.selection_page, image=back_image, text="")
        label_with_back.place(relx=0.5, rely=0.6, anchor="center")

        LOGO_path = r"/Users/asel/Documents/python/kurs/LOGO.png"
        LOGO_image = CTkImage(Image.open(LOGO_path), size=(165.05, 25.89))
        label_with_LOGO = CTkLabel(self.selection_page, image=LOGO_image, text="")
        label_with_LOGO.place(relx=0.3, rely=0.05, anchor="center")

        self.card_frame = CTkFrame(
        self.selection_page,
        width=377,
        height=550,
        corner_radius=25,
        fg_color="#3A3F4C")
        self.card_frame.place(relx=0.5, rely=0.68, anchor="center")

    

        label = CTkLabel(self.card_frame, text="What is your name?", font=("Poppins Semibold", 18), text_color="#FFFFFF")
        label.place(relx=0.5, rely=0.1, anchor="center")

        entry = CTkEntry(self.card_frame, placeholder_text="Write your name...", corner_radius=15, placeholder_text_color="#DC7AFD", fg_color="#C82CFC",font=("Poppins regular", 15),width=300,height=50)
        entry.place(relx=0.5, rely=0.2, anchor="center")

        label = CTkLabel(self.card_frame, text="Choose the game", font=("Poppins Semibold", 18), text_color="#FFFFFF")
        label.place(relx=0.5, rely=0.35, anchor="center")

        label = CTkLabel(self.card_frame, text="Choose the option", font=("Poppins Semibold", 18), text_color="#FFFFFF")
        label.place(relx=0.5, rely=0.6, anchor="center")

        CTkButton(
            self.card_frame,
            text="Play with computer",
            fg_color="#C82CFC",
            corner_radius=15,
            width=154,
            height=50,
            command=lambda: self.switch_to_game("PvC"),
            font=("Poppins SemiBold", 14),
            text_color="#000000"
        ).place(relx=0.27, rely=0.7, anchor="center")

        CTkButton(
            self.card_frame,
            text="2 players",
            fg_color="#C82CFC",
            corner_radius=15,
            width=154,
            height=50,
            command=lambda: self.switch_to_game("PvP"),
            font=("Poppins SemiBold", 14),
            text_color="#FFFFFF"
        ).place(relx=0.75, rely=0.7, anchor="center")

        # Режим выбора
        self.button_3x3 = CTkButton(
        self.card_frame, text="3x3", command=lambda: self.set_size(3),
        font=("Poppins SemiBold", 16),
        corner_radius=15,
        fg_color="#FFFFFF",
        width=154,
        height=42
)
        self.button_3x3.place(relx=0.25, rely=0.45, anchor="center")

        self.button_5x5 = CTkButton(
        self.card_frame, text="5x5", command=lambda: self.set_size(5),
        font=("Poppins SemiBold", 16),
        corner_radius=15,
        fg_color="#28E376",
        width=154,
        height=42
)
        self.button_5x5.place(relx=0.75, rely=0.45, anchor="center")

# Метод для изменения размера и обновления цветов кнопок
    def set_size(self, size):
    # Обновляем размер игры
        self.size = size  # Обновляем self.size, чтобы выбор сохранялся
    # Обновляем цвета кнопок
        if size == 3:
            self.button_3x3.configure(fg_color="#28E376")  # Зеленый цвет
            self.button_5x5.configure(fg_color="#FFFFFF")  # Белый цвет
        elif size == 5:
            self.button_3x3.configure(fg_color="#FFFFFF")  # Белый цвет
            self.button_5x5.configure(fg_color="#28E376")  # Зеленый цвет




    def switch_to_game(self, mode):
        self.mode = mode
        self.selection_page.pack_forget()
        self.create_game_page()





    # Главная страница игры
    def create_game_page(self):
        self.game = TicTacToeGame(self.size)
        self.game_page = CTkFrame(self.main_frame, fg_color="#1A1B1F")
        self.game_page.pack(fill="both", expand=True)

        # Создаем подложку
        background_frame = CTkFrame(
            self.game_page, 
            width=356, 
            height=357, 
            corner_radius=32, 
            fg_color="#282B33"
        )
        background_frame.place(relx=0.5, rely=0.5, anchor="center")

        # Создаем сетку для кнопок
        self.buttons_frame = CTkFrame(background_frame, fg_color="transparent")
        self.buttons_frame.place(relx=0.5, rely=0.5, anchor="center")

        # Задаем размеры кнопок в зависимости от размера игры
        if self.size == 3:
            button_size = 98
            corner_radius = 27
            padding = 5  # Отступы между кнопками
        elif self.size == 5:
            button_size = 60
            corner_radius = 15
            padding = 3  # Отступы между кнопками для 5x5

        self.buttons = []
        for i in range(self.size * self.size):
            button = CTkButton(
                self.buttons_frame,
                text="",
                width=button_size,
                height=button_size,
                font=("Poppins Bold", 14),
                corner_radius=corner_radius,
                fg_color="#181818",
                command=lambda index=i: self.player_move(index),
            )
            button.grid(
                row=i // self.size,  # Расчет строки в зависимости от размера
                column=i % self.size,  # Расчет столбца в зависимости от размера
                padx=padding,  # Горизонтальные отступы
                pady=padding,  # Вертикальные отступы
            )
            self.buttons.append(button)

        # Установка размеров для всей сетки
        grid_size = (button_size + 2 * padding) * self.size
        self.buttons_frame.configure(width=grid_size, height=grid_size)

        # Добавление кнопки "Go Back"
        go_back_button = CTkButton(
            self.game_page,
            text="Go Back",
            fg_color="#282B33",
            corner_radius=25,
            width=135,
            height=50,
            font=("Poppins Regular", 16),
            command=self.go_back_to_mode_selection
        )
        go_back_button.place(relx=0.25, rely=0.85, anchor="center")

        # Добавление кнопки "Restart Game"
        restart_button = CTkButton(
            self.game_page,
            text="Restart Game",
            fg_color="#FFC107",
            text_color="#1A1B1F",
            corner_radius=25,
            width=135,
            height=50,
            font=("Poppins Regular", 16),
            command=self.restart_game
        )
        restart_button.place(relx=0.7, rely=0.85, anchor="center")

    def restart_game(self):
        self.game_page.pack_forget()
        self.create_game_page()

    def go_back_to_mode_selection(self):
        self.game_page.pack_forget()
        self.create_mode_selection_page()

            
    def player_move(self, index):
        if self.game.make_move(index, self.game.current_player):
            current_button = self.buttons[index]
            if self.game.current_player == "X":
                current_button.configure(text="X", font=("Poppins Black", 50), text_color="#FFFFFF")
            else:
                current_button.configure(text="O", font=("Poppins Black", 50), text_color="#C82CFC")

            winner = self.game.check_winner()
            if winner:
                self.end_game(winner)
            else:
                self.game.current_player = "O" if self.game.current_player == "X" else "X"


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

class YourClass:
    def __init__(self):
        # Создаем ссылки на кнопки
        self.button_3x3 = CTkButton(
            self.card_frame, text="3x3", command=lambda: self.set_size(3),
            font=("Poppins SemiBold", 14),
            fg_color="#FFFFFF",
            width=154,
            height=42
        )
        self.button_3x3.place(relx=0.25, rely=0.45, anchor="center")
        
        self.button_5x5 = CTkButton(
            self.card_frame, text="5x5", command=lambda: self.set_size(5),
            font=("Poppins SemiBold", 14),
            fg_color="#28E376",
            width=154,
            height=42
        )
        self.button_5x5.place(relx=0.75, rely=0.45, anchor="center")

    def set_size(self, size):
        # Логика изменения размера (например, 3 или 5)
        self.size = size

        # Обновление цвета кнопок
        if size == 3:
            self.button_3x3.configure(fg_color="#28E376")  # Зеленый цвет
            self.button_5x5.configure(fg_color="#FFFFFF")  # Белый цвет
        elif size == 5:
            self.button_3x3.configure(fg_color="#FFFFFF")  # Белый цвет
            self.button_5x5.configure(fg_color="#28E376")  # Зеленый цвет

if __name__ == "__main__":
    app = TicTacToeApp()
    app.mainloop()
