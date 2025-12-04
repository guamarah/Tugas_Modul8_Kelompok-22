import tkinter as tk
import random

# =========================
# CLASS SNAKE GAME
# =========================
class SnakeGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Snake Game - Python GUI")

        self.canvas_size = 400
        self.cell = 20
        self.canvas = tk.Canvas(root, width=self.canvas_size, height=self.canvas_size, bg="black")
        self.canvas.pack()

        # Kondisi awal
        self.game_running = False

        # Buat start screen
        self.show_start_screen()

        # Key events
        root.bind("<Up>", lambda e: self.change_direction("UP"))
        root.bind("<Down>", lambda e: self.change_direction("DOWN"))
        root.bind("<Left>", lambda e: self.change_direction("LEFT"))
        root.bind("<Right>", lambda e: self.change_direction("RIGHT"))

    # =========================
    # START SCREEN
    # =========================
    def show_start_screen(self):
        self.canvas.delete("all")

        # **Judul Kelompok 22**
        self.canvas.create_text(
            self.canvas_size // 2, 80,
            text="Kelompok 22",
            fill="cyan",
            font=("Arial", 26, "bold")
        )

        # Judul Game
        self.canvas.create_text(
            self.canvas_size // 2, 150,
            text="SNAKE GAME",
            fill="lightgreen",
            font=("Arial", 28, "bold")
        )

        # Instruksi
        self.canvas.create_text(
            self.canvas_size // 2, 230,
            text="Click anywhere to START",
            fill="white",
            font=("Arial", 16)
        )

        # Bind click
        self.canvas.bind("<Button-1>", self.start_game)

    # =========================
    # MULAI GAME
    # =========================
    def start_game(self, event):
        self.canvas.unbind("<Button-1>")
        self.game_running = True

        self.snake = [(100, 100), (80, 100), (60, 100)]
        self.direction = "RIGHT"
        self.score = 0

        self.score_text = self.canvas.create_text(
            50, 10, fill="white", text=f"Score: {self.score}", font=("Arial", 12)
        )

        self.create_food()
        self.game_loop()

    # =========================
    # GANTI ARAH
    # =========================
    def change_direction(self, new_dir):
        if not self.game_running:
            return

        opposite = {"UP": "DOWN", "DOWN": "UP", "LEFT": "RIGHT", "RIGHT": "LEFT"}

        if new_dir != opposite[self.direction]:  
            self.direction = new_dir

    # =========================
    # BUAT MAKANAN
    # =========================
    def create_food(self):
        x = random.randrange(0, self.canvas_size, self.cell)
        y = random.randrange(0, self.canvas_size, self.cell)
        self.food = (x, y)

    # =========================
    # GAME LOOP
    # =========================
    def game_loop(self):
        if not self.game_running:
            return

        self.move_snake()

        if self.check_collision():
            self.game_over()
            return

        self.draw()
        self.root.after(120, self.game_loop)

    # =========================
    # GERAKAN ULAR
    # =========================
    def move_snake(self):
        head_x, head_y = self.snake[0]

        if self.direction == "UP":
            head_y -= self.cell
        elif self.direction == "DOWN":
            head_y += self.cell
        elif self.direction == "LEFT":
            head_x -= self.cell
        elif self.direction == "RIGHT":
            head_x += self.cell

        new_head = (head_x, head_y)
        self.snake.insert(0, new_head)

        # Jika makan
        if new_head == self.food:
            self.score += 1
            self.canvas.itemconfig(self.score_text, text=f"Score: {self.score}")
            self.create_food()
        else:
            self.snake.pop()

    # =========================
    # CEK TABRAKAN
    # =========================
    def check_collision(self):
        head_x, head_y = self.snake[0]

        if head_x < 0 or head_x >= self.canvas_size or head_y < 0 or head_y >= self.canvas_size:
            return True

        if self.snake[0] in self.snake[1:]:
            return True

        return False

    # =========================
    # DRAW GAME
    # =========================
    def draw(self):
        self.canvas.delete("all")

        fx, fy = self.food
        self.canvas.create_rectangle(fx, fy, fx + self.cell, fy + self.cell, fill="red")

        for i, (x, y) in enumerate(self.snake):
            color = "lightgreen" if i == 0 else "green"
            self.canvas.create_rectangle(x, y, x + self.cell, y + self.cell, fill=color)

        self.score_text = self.canvas.create_text(
            50, 10, fill="white", text=f"Score: {self.score}", font=("Arial", 12)
        )

    # =========================
    # GAME OVER
    # =========================
    def game_over(self):
        self.game_running = False
        self.canvas.delete("all")

        self.canvas.create_text(
            self.canvas_size // 2,
            self.canvas_size // 2 - 20,
            fill="white",
            text=f"GAME OVER\nScore: {self.score}",
            font=("Arial", 20)
        )

        self.canvas.create_text(
            self.canvas_size // 2,
            self.canvas_size // 2 + 40,
            fill="lightgreen",
            text="Click to Restart",
            font=("Arial", 15)
        )

        self.canvas.bind("<Button-1>", self.start_game)


# =========================
# MAIN PROGRAM
# =========================
root = tk.Tk()
game = SnakeGame(root)
root.mainloop()
