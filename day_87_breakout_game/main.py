import tkinter as tk

WIDTH = 600
HEIGHT = 450

root = tk.Tk()
root.title("Breakout Game")
root.resizable(False, False)

score = 0
running = True
dx = 3
dy = -3

score_label = tk.Label(root, text="Score: 0", font=("Arial", 14))
score_label.pack()

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
canvas.pack()

# Paddle
paddle = canvas.create_rectangle(260, 410, 350, 420, fill="white")

# Ball
ball = canvas.create_oval(295, 380, 305, 390, fill="white")

# Bricks
bricks = []

for row in range(5):
    for col in range(8):
        x = 20 + col * 72
        y = 30 + row * 25

        brick = canvas.create_rectangle(
            x, y, x + 65, y + 18,
            fill="red"
        )
        bricks.append(brick)

# Move paddle
def move_paddle(event):
    x1, y1, x2, y2 = canvas.coords(paddle)

    if event.keysym == "Left" and x1 > 0:
        canvas.move(paddle, -25, 0)

    elif event.keysym == "Right" and x2 < WIDTH:
        canvas.move(paddle, 25, 0)

root.bind("<Left>", move_paddle)
root.bind("<Right>", move_paddle)

# Game loop
def game_loop():
    global dx, dy, score, running

    if not running:
        return

    canvas.move(ball, dx, dy)

    x1, y1, x2, y2 = canvas.coords(ball)

    # Wall collision
    if x1 <= 0 or x2 >= WIDTH:
        dx = -dx

    if y1 <= 0:
        dy = -dy

    # Paddle collision
    px1, py1, px2, py2 = canvas.coords(paddle)

    if x2 >= px1 and x1 <= px2 and y2 >= py1 and y1 <= py2 and dy > 0:
        dy = -dy

    # Brick collision
    for brick in bricks[:]:
        bx1, by1, bx2, by2 = canvas.coords(brick)

        if x2 >= bx1 and x1 <= bx2 and y2 >= by1 and y1 <= by2:
            canvas.delete(brick)
            bricks.remove(brick)

            dy = -dy
            score += 10
            score_label.config(text=f"Score: {score}")
            break

    # Game over
    if y2 >= HEIGHT:
        running = False
        canvas.create_text(
            300, 225, text="GAME OVER",
            fill="white", font=("Arial", 25, "bold")
        )

    # Win
    elif len(bricks) == 0:
        running = False
        canvas.create_text(
            300, 225, text="YOU WIN!",
            fill="yellow", font=("Arial", 25, "bold")
        )

    else:
        root.after(20, game_loop)

game_loop()

root.mainloop()