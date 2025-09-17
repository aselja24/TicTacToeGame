from customtkinter import *
from PIL import Image, ImageTk, ImageSequence
import pygame  
import os



class TicTacToeGame:
    def __init__(self, size=3):
        self.size = size
        self.board = [""] * (size * size)
        self.current_player = "X"
        self.max_depth = TicTacToeGame.max_depth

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

        #счетчик 
        self.score_x = 0  
        self.score_o = 0  

        self.main_frame = CTkFrame(self, fg_color="#1A1B1F")
        self.main_frame.pack(fill="both", expand=True)

        pygame.init()
        pygame.mixer.init()
        pygame.mixer.music.load(os.path.join(os.path.dirname(__file__), "muzictictac.mp3"))
        pygame.mixer.music.play(-1)  

        self.create_welcome_page()

    def create_welcome_page(self):
        self.welcome_page = CTkFrame(self.main_frame, fg_color="#1A1B1F")
        self.welcome_page.pack(fill="both", expand=True)

        # Загрузка GIF
        self.gif_label = CTkLabel(self.welcome_page, text="")
        self.gif_label.place(relx=0.3, rely=0.12, anchor="center")
        
        # Загрузка GIF
        self.gif_path = os.path.join(os.path.dirname(__file__), "12345.gif")
        self.frames = self.load_gif(self.gif_path)
        
        # Анимация
        self.current_frame = 0
        self.animate_gif()

        # Загрузка GIF
        self.gif2_label = CTkLabel(self.welcome_page, text="")
        self.gif2_label.place(relx=0.7, rely=0.87, anchor="center")
        
        # Загрузка GIF
        self.gif2_path = os.path.join(os.path.dirname(__file__), "12345fliped.gif")
        self.frames2 = self.load_gif2(self.gif2_path)
        
        # Анимация
        self.current_frame2 = 0
        self.animate_gif2()

        LOGO_path = os.path.join(os.path.dirname(__file__), "LOGO.png")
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
            text="Start",
            fg_color="#3A50FD",
            corner_radius=25,
            width=135,
            height=42, 
            command=self.switch_to_mode_selection,
            font=("Poppins Bold", 20)
        ).place(x=120, y=380)
        

    def load_gif(self, gif_path):
        """Загрузка кадров GIF."""
        gif_image = Image.open(gif_path)
        frames = [ImageTk.PhotoImage(frame.copy()) for frame in ImageSequence.Iterator(gif_image)]
        return frames

    def animate_gif(self):
        """Анимация GIF."""
        if self.frames:
            self.gif_label.configure(image=self.frames[self.current_frame])
            self.current_frame = (self.current_frame + 1) % len(self.frames)
            self.after(100, self.animate_gif)

    
    def load_gif2(self, gif2_path):
        """Загрузка кадров GIF."""
        gif2_image = Image.open(gif2_path)
        frames2 = [ImageTk.PhotoImage(frame.copy()) for frame in ImageSequence.Iterator(gif2_image)]
        return frames2

    def animate_gif2(self):
        """Анимация GIF."""
        if self.frames2:
            self.gif2_label.configure(image=self.frames2[self.current_frame2])
            self.current_frame2 = (self.current_frame2 + 1) % len(self.frames2)
            self.after(100, self.animate_gif2)

        image_path = os.path.join(os.path.dirname(__file__), "O.png")
        photo_image = CTkImage(Image.open(image_path), size=(210, 210))  
        label_with_image = CTkLabel(self.welcome_page, image=photo_image, text="")
        label_with_image.place(relx=0.2, rely=0.90, anchor="center")

        image_2_path = os.path.join(os.path.dirname(__file__), "X.png")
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

        back_path = os.path.join(os.path.dirname(__file__), "Group 14.png")
        back_image = CTkImage(Image.open(back_path), size=(337, 559))
        label_with_back = CTkLabel(self.selection_page, image=back_image, text="")
        label_with_back.place(relx=0.5, rely=0.55, anchor="center")

        LOGO_path = os.path.join(os.path.dirname(__file__), "LOGO.png")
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
        label.place(relx=0.5, rely=0.07, anchor="center")

        label = CTkLabel(self.card_frame, text="O player", font=("Poppins Regular", 14), text_color="#FFFFFF")
        label.place(relx=0.5, rely=0.13, anchor="center")

        self.user1_name = ""

        self.entry1 = CTkEntry(self.card_frame, placeholder_text="Write your name...", corner_radius=15, placeholder_text_color="#DC7AFD", fg_color="#C82CFC",font=("Poppins regular", 15),width=300,height=50)
        self.entry1.place(relx=0.5, rely=0.2, anchor="center")

        label = CTkLabel(self.card_frame, text="X player", font=("Poppins Regular", 14), text_color="#FFFFFF")
        label.place(relx=0.5, rely=0.3, anchor="center")

        self.user2_name = ""

        self.entry2 = CTkEntry(self.card_frame, placeholder_text="Write your name...", corner_radius=15, placeholder_text_color="#DC7AFD", fg_color="#C82CFC",font=("Poppins regular", 15),width=300,height=50)
        self.entry2.place(relx=0.5, rely=0.37, anchor="center")

        label = CTkLabel(self.card_frame, text="Choose the game", font=("Poppins Semibold", 18), text_color="#FFFFFF")
        label.place(relx=0.5, rely=0.5, anchor="center")

        label = CTkLabel(self.card_frame, text="Choose the option", font=("Poppins Semibold", 18), text_color="#FFFFFF")
        label.place(relx=0.5, rely=0.7, anchor="center")

        CTkButton(
            self.card_frame,
            text="Play with computer",
            fg_color="#C82CFC",
            corner_radius=25,
            width=120,
            height=50,
            command=lambda: self.switch_to_game("PvC"),
            font=("Poppins Semibold", 14),
            text_color="#FFFFFF"
        ).place(relx=0.3, rely=0.8, anchor="center")

        CTkButton(
            self.card_frame,
            text="2 players",
            fg_color="#C82CFC",
            corner_radius=25,
            width=100,
            height=50,
            command=lambda: self.switch_to_game("PvP"),
            font=("Poppins Semibold", 14),
            text_color="#FFFFFF"
        ).place(relx=0.8, rely=0.8, anchor="center")


        # Режим выбора
        self.button_3x3 = CTkButton(
        self.card_frame, text="3x3", command=lambda: self.set_size(3),
        font=("Poppins SemiBold", 14),
        text_color="#181818",
        fg_color="#28E376",
        corner_radius=25,
        width=154,
        height=42)
        self.button_3x3.place(relx=0.25, rely=0.6, anchor="center")

        self.button_5x5 = CTkButton(
        self.card_frame, text="5x5", command=lambda: self.set_size(5),
        font=("Poppins SemiBold", 14),
        text_color="#181818",
        fg_color="#FFFFFF",
        corner_radius=25,
        width=154,
        height=42)
        self.button_5x5.place(relx=0.75, rely=0.6, anchor="center")

        button_size = 30

        
        info_image = CTkImage(
            light_image=Image.open("info.png"),
            size=(15, 15)
        )

        CTkButton(
            self.selection_page,
            text="",
            image=info_image,
            fg_color="#3A3F4C",
            corner_radius=button_size // 2,
            width=button_size,
            height=button_size,
            command=self.open_new_page
        ).place(relx=0.95, rely=0.05, anchor="ne")
    

    def open_new_page(self):
        # Закрытие текущей страницы и создание новой
        self.selection_page.destroy()
        self.create_new_page()

    def create_new_page(self):
        # Создание новой страницы 
        self.new_page = CTkFrame(self.main_frame, fg_color="#1A1B1F")
        self.new_page.pack(fill="both", expand=True)

        CTkLabel(
            self.new_page, text="Game creators:",
            font=("Poppins Semibold", 30), text_color="#C82CFC"
        ).place(relx=0.3, rely=0.2, anchor="center")

        CTkLabel(
            self.new_page, text="Inai students",
            font=("Poppins Regular", 20), text_color="#FFFFFF"
        ).place(relx=0.2, rely=0.35, anchor="center")

        CTkLabel(
            self.new_page, text="Bulatova Rukhsari",
            font=("Poppins Regular", 20), text_color="#FFFFFF"
        ).place(relx=0.25, rely=0.37, anchor="center")

        CTkLabel(
            self.new_page, text="Jyldyzbekova Asel",
            font=("Poppins Regular", 20), text_color="#FFFFFF"
        ).place(relx=0.25, rely=0.39, anchor="center")


        CTkButton(
            self.new_page,
            text="<",
            font=("Poppins Regular", 25),
            text_color="transparent",
            fg_color="#C82CFC",
            corner_radius=25,
            width=40,
            height=40,
            command=self.go_back2_to_mode_selection  # Метод перехода
        ).place(relx=0.25, rely=0.15, anchor="ne")


    

    # Метод для изменения размера и обновления цветов кнопок
    def set_size(self, size):
        # Обновляем размер игры
        self.size = size  
        
        # Обновляем цвета кнопок
        if size == 3:
            self.button_3x3.configure(fg_color="#28E376")  
            self.button_5x5.configure(fg_color="#FFFFFF")  
        elif size == 5:
            self.button_3x3.configure(fg_color="#FFFFFF")  
            self.button_5x5.configure(fg_color="#28E376")  

        # Устанавливаем глубину Minimax в зависимости от размера
        if self.size == 3:
            TicTacToeGame.max_depth = 7
        elif self.size == 5:
            TicTacToeGame.max_depth = 3


    def switch_to_game(self, mode):
        self.mode = mode
        self.selection_page.pack_forget()
        self.create_game_page()

    # Главная страница игры
    def create_game_page(self):
        self.game = TicTacToeGame(self.size)
        self.game_page = CTkFrame(self.main_frame, fg_color="#1A1B1F")
        self.game_page.pack(fill="both", expand=True)

        label = CTkLabel(self.game_page, text="vs", font=("Poppins Semibold", 20), text_color="#FFFFFF")
        label.place(relx=0.49, rely=0.2, anchor="center")

        LOGO_path = os.path.join(os.path.dirname(__file__), "LOGO.png")
        LOGO_image = CTkImage(Image.open(LOGO_path), size=(165.05, 25.89))
        label_with_LOGO = CTkLabel(self.game_page, image=LOGO_image, text="")
        label_with_LOGO.place(relx=0.3, rely=0.05, anchor="center")

        self.counter_o = CTkFrame(
        self.game_page,
        width=90,
        height=123,
        corner_radius=50,
        fg_color="#3A3F4C")
        self.counter_o.place(relx=0.26, rely=0.2, anchor="center")
        
        self.counter_x = CTkFrame(
        self.game_page,
        width=90,
        height=123,
        corner_radius=50,
        fg_color="#3A3F4C")
        self.counter_x.place(relx=0.72, rely=0.2, anchor="center")

        # Добавление кнопки "Go Back"
        go_back_button = CTkButton(
            self.game_page,
            text="Go Back",
            text_color="#FFFFFF",
            fg_color="#282B33",
            width=135,
            height=42,
            font=("Poppins Regular", 16),
            corner_radius= 30,
            command=self.go_back_to_mode_selection
        )
        go_back_button.place(relx=0.27, rely=0.4, anchor="center")

        # Кнопка "Restart Game"
        restart_button = CTkButton(
            self.game_page,
            text="Restart Game",
            text_color="#1A1B1F",
            fg_color="#FFC107",
            width=135,
            height=42,
            font=("Poppins Regular", 16),
            corner_radius= 30,
            command=self.restart_game
        )
        restart_button.place(relx=0.7, rely=0.4, anchor="center")

        # Кнопка "Reset Scores"
        reset_scores_button = CTkButton(
            self.game_page,
            text="Reset Scores",
            text_color="#FFFFFF",
            fg_color="#C82CFC",
            width=81,
            height=26,
            font=("Poppins Regular", 12),
            corner_radius=40,
            command=self.reset_scores
        )
        reset_scores_button.place(relx=0.5, rely=0.95, anchor="center")

        # Определение размеров кнопок и отступов в зависимости от размера поля
        if self.size == 3:
            button_size = 100  
            padding = 9       
            corner_radius = 25  
        elif self.size == 5:
            button_size = 60  
            padding = 7      
            corner_radius = 11  

        self.buttons = []

        page_width = 377
        page_height = 719

        offset_y = 130

        for i in range(len(self.game.board)):
            button = CTkButton(
                self.game_page,
                text="",
                width=button_size, 
                height=button_size, 
                font=("Poppins Bold", 30),
                corner_radius=corner_radius,
                fg_color="#3A3F4C",  
                command=lambda index=i: self.player_move(index),
            )
            # Вычисление позиции кнопки в зависимости от сетки и центрации
            x_position = (page_width - (self.size * button_size + (self.size - 1) * padding)) / 2
            y_position = (page_height - (self.size * button_size + (self.size - 1) * padding)) / 2 + offset_y

            button.place(
                x=x_position + (i % self.size) * (button_size + padding),
                y=y_position + (i // self.size) * (button_size + padding),
                anchor="nw"
            )
            self.buttons.append(button)

        self.user1_name = self.entry1.get()
        # Панель имя игрока
        user1_label = CTkLabel(self.game_page, text=f"{self.user1_name}", font=("Poppins Regular", 16))
        user1_label.place(relx=0.26, rely=0.33, anchor="center")

        self.user2_name = self.entry2.get()
        # Панель имя второго игрока
        user2_label = CTkLabel(self.game_page, text=f"{self.user2_name}", font=("Poppins Regular", 16))
        user2_label.place(relx=0.73, rely=0.33, anchor="center")

        
        ooo_path = os.path.join(os.path.dirname(__file__), "ooo.png")
        ooo_image = CTkImage(Image.open(ooo_path), size=(25, 25))
        label_with_ooo = CTkLabel(self.counter_o, image=ooo_image, text="")
        label_with_ooo.place(relx=0.5, rely=0.35, anchor="center")

        
        xxx_path = os.path.join(os.path.dirname(__file__), "xxx.png")
        xxx_image = CTkImage(Image.open(xxx_path), size=(25, 25))
        label_with_xxx = CTkLabel(self.counter_x, image=xxx_image, text="")
        label_with_xxx.place(relx=0.5, rely=0.35, anchor="center")

        # Счётчики очков
        self.score_label_x = CTkLabel(
            self.counter_x,
            text=f"{self.score_x}",
            font=("Poppins bold", 16),
            text_color="#FFFFFF"
        )
        self.score_label_x.place(relx=0.5, rely=0.72, anchor="center")

        self.score_label_o = CTkLabel(
            self.counter_o,
            text=f"{self.score_o}",
            font=("Poppins bold", 16),
            text_color="#FFFFFF"
        )
        self.score_label_o.place(relx=0.5, rely=0.72, anchor="center")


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
            if self.game.board[i] == "X":
                self.buttons[i].configure(text=self.game.board[i], text_color="#C82CFC")
            elif self.game.board[i] == "O":
                self.buttons[i].configure(text=self.game.board[i], text_color="#FFFFFF")
            else:
                self.buttons[i].configure(text=self.game.board[i], text_color="#FFFFFF")

    def end_game(self, winner):
        if winner == "X":
            self.score_x += 1
        elif winner == "O":
            self.score_o += 1

        # Обновляем счётчики очков
        self.score_label_x.configure(text=f"{self.score_x}")
        self.score_label_o.configure(text=f"{self.score_o}")

        self.show_winner_frame(winner)

    def show_winner_frame(self, winner):

        self.winner_frame = CTkFrame(
            self.game_page,
            width=330,
            height=180,
            corner_radius=25,
            fg_color="#3A3F4C",
        )
        self.winner_frame.place(relx=0.5, rely=0.45, anchor="center")

        # Определение пути и загрузка изображения
        if winner == "O":
            image_path = os.path.join(os.path.dirname(__file__), "o_won.png")
        elif winner == "X":
            image_path = image_path = os.path.join(os.path.dirname(__file__), "x_won.png")
        else:
            image_path = os.path.join(os.path.dirname(__file__), "1_1.png")

        # Загрузка изображения, если путь указан
        if image_path:
            try:
                image = CTkImage(Image.open(image_path), size=(100, 50))
                image_label = CTkLabel(self.winner_frame, image=image, text="")
                image_label.place(relx=0.5, rely=0.3, anchor="center")
            except Exception as e:
                print(f"Ошибка загрузки изображения: {e}")

        # Текст результата
        result_text = f"Game Over! Winner: {winner}" if winner in ["X", "O"] else "Draw!!"
        CTkLabel(
            self.winner_frame,
            text=result_text,
            font=("Poppins Semibold", 16),
            text_color="#FFFFFF",
        ).place(relx=0.5, rely=0.6, anchor="center")

        ok_button = CTkButton(
            self.winner_frame,
            text="Ok",
            text_color="#FFFFFF",
            fg_color="#C82CFC",
            width=80,
            height=35,
            font=("Poppins Regular", 14),
            corner_radius= 30,
            command=self.restart_game
        )
        ok_button.place(relx=0.5, rely=0.8, anchor="center")

    def restart_game(self):
        self.game_page.pack_forget()
        self.create_game_page()

    def reset_scores(self):
        self.score_x = 0
        self.score_o = 0
        self.score_label_x.configure(text=f"{self.score_x}")
        self.score_label_o.configure(text=f"{self.score_o}")

    def go_back_to_mode_selection(self):
        self.game_page.pack_forget()
        self.create_mode_selection_page()
    
    def go_back2_to_mode_selection(self):
        self.new_page.pack_forget()
        self.create_mode_selection_page()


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
        self.game_size = size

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
