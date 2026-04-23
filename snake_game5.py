import tkinter as tk
import random
import time
import winsound  # To play sound effects on Windows

# Initialize the Tkinter window
root = tk.Tk()
root.title("Dangerous Snake Game")
root.resizable(False, False)

# Set the dimensions of the game window
WIDTH = 600
HEIGHT = 400
GRID_SIZE = 20

# Set up the canvas
canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg='black')
canvas.pack()

# Game variables
snake = [(100, 100), (80, 100), (60, 100)]  # List of coordinates for the snake
snake_direction = 'Right'
food = None
score = 0
level = 1
speed = 100  # Time delay for each game loop (in milliseconds)
game_paused = False
high_score = 0
obstacles = []
moving_obstacles = []
enemy_snake = [(300, 200), (280, 200), (260, 200)]  # Enemy snake starting position
skin_color = 'green'  # Default snake skin color
power_ups = []  # Initialize power_ups list

# Function to generate food at a random position
def generate_food():
    global food
    food_x = random.randint(0, (WIDTH // GRID_SIZE) - 1) * GRID_SIZE
    food_y = random.randint(0, (HEIGHT // GRID_SIZE) - 1) * GRID_SIZE
    food = (food_x, food_y)
    # Create food as a small round shape (oval/circle)
    canvas.create_oval(food_x, food_y, food_x + GRID_SIZE, food_y + GRID_SIZE, fill='red', outline='red')

# Function to generate moving obstacles
def generate_moving_obstacles():
    global moving_obstacles
    moving_obstacles.clear()
    for _ in range(3):  # Generate 3 moving obstacles
        obs_x = random.randint(0, (WIDTH // GRID_SIZE) - 1) * GRID_SIZE
        obs_y = random.randint(0, (HEIGHT // GRID_SIZE) - 1) * GRID_SIZE
        moving_obstacles.append({'pos': (obs_x, obs_y), 'direction': random.choice(['left', 'right', 'up', 'down'])})

# Function to generate the regular obstacles
def generate_obstacles():
    global obstacles
    obstacles.clear()
    for _ in range(5):  # Generate 5 obstacles
        obs_x = random.randint(0, (WIDTH // GRID_SIZE) - 1) * GRID_SIZE
        obs_y = random.randint(0, (HEIGHT // GRID_SIZE) - 1) * GRID_SIZE
        obstacles.append((obs_x, obs_y))
        canvas.create_rectangle(obs_x, obs_y, obs_x + GRID_SIZE, obs_y + GRID_SIZE, fill='gray', outline='black')

# Function to generate power-ups
def generate_power_ups():
    global power_ups
    power_ups.clear()
    for _ in range(2):  # Generate 2 power-ups
        power_up_x = random.randint(0, (WIDTH // GRID_SIZE) - 1) * GRID_SIZE
        power_up_y = random.randint(0, (HEIGHT // GRID_SIZE) - 1) * GRID_SIZE
        power_ups.append((power_up_x, power_up_y))
        canvas.create_rectangle(power_up_x, power_up_y, power_up_x + GRID_SIZE, power_up_y + GRID_SIZE, fill='blue', outline='blue')

# Function to move the enemy snake
def move_enemy_snake():
    global enemy_snake
    head_x, head_y = enemy_snake[0]
    direction = random.choice(['left', 'right', 'up', 'down'])
    if direction == 'left':
        head_x -= GRID_SIZE
    elif direction == 'right':
        head_x += GRID_SIZE
    elif direction == 'up':
        head_y -= GRID_SIZE
    elif direction == 'down':
        head_y += GRID_SIZE

    new_head = (head_x, head_y)
    enemy_snake = [new_head] + enemy_snake[:-1]

    # Draw the enemy snake
    canvas.delete("enemy_snake")
    for segment in enemy_snake:
        canvas.create_rectangle(segment[0], segment[1], segment[0] + GRID_SIZE, segment[1] + GRID_SIZE, fill='red', outline='black', tags="enemy_snake")

# Draw the snake
def draw_snake():
    canvas.delete("snake")  # Clear previous snake positions
    for segment in snake:
        canvas.create_rectangle(segment[0], segment[1], segment[0] + GRID_SIZE, segment[1] + GRID_SIZE, fill=skin_color, outline='black', tags="snake")

# Update the position of the snake
def update_snake():
    global snake, snake_direction, score, level, speed, game_paused

    if game_paused:
        return

    head_x, head_y = snake[0]

    if snake_direction == 'Left':
        head_x -= GRID_SIZE
    elif snake_direction == 'Right':
        head_x += GRID_SIZE
    elif snake_direction == 'Up':
        head_y -= GRID_SIZE
    elif snake_direction == 'Down':
        head_y += GRID_SIZE

    new_head = (head_x, head_y)

    # Check if the snake hits the wall, itself, or moving obstacles
    if (head_x < 0 or head_x >= WIDTH or head_y < 0 or head_y >= HEIGHT or new_head in snake or new_head in obstacles or new_head in moving_obstacles):
        game_over()
        return

    # Check if the snake eats the food
    if new_head == food:
        snake = [new_head] + snake
        score += 10
        generate_food()  # Generate new food
        play_sound('eat_food.wav')  # Play sound when the snake eats food

        # Increase the level and speed after every 5 food items eaten
        if score % 50 == 0:
            level += 1
            speed -= 10  # Increase the speed of the snake
            play_sound('level_up.wav')  # Play a sound on level-up

    # Move the snake forward (remove the last segment)
    snake = [new_head] + snake[:-1]  

    draw_snake()
    update_score()

# Control the direction of the snake using arrow keys
def change_direction(event):
    global snake_direction
    if event.keysym == 'Left' and snake_direction != 'Right':
        snake_direction = 'Left'
    elif event.keysym == 'Right' and snake_direction != 'Left':
        snake_direction = 'Right'
    elif event.keysym == 'Up' and snake_direction != 'Down':
        snake_direction = 'Up'
    elif event.keysym == 'Down' and snake_direction != 'Up':
        snake_direction = 'Down'

# Display the score and level on the screen
def update_score():
    canvas.delete("score")
    canvas.create_text(WIDTH // 2, 20, text=f"Score: {score}", fill="white", font=("Arial", 18), tags="score")
    canvas.create_text(WIDTH // 2, 40, text=f"Level: {level}", fill="white", font=("Arial", 18), tags="score")

# Game over function
def game_over():
    global high_score
    canvas.create_text(WIDTH // 2, HEIGHT // 2, text="GAME OVER", fill="red", font=("Arial", 36))
    canvas.create_text(WIDTH // 2, HEIGHT // 2 + 40, text=f"Final Score: {score}", fill="white", font=("Arial", 18))

    if score > high_score:
        high_score = score
        canvas.create_text(WIDTH // 2, HEIGHT // 2 + 70, text=f"New High Score: {high_score}", fill="yellow", font=("Arial", 18))
    
    canvas.after(2000, root.quit)

# Play sound effects
def play_sound(file):
    try:
        winsound.PlaySound(file, winsound.SND_FILENAME)
    except:
        pass  # Ignore if the sound file is not found (for platforms other than Windows)

# Pause and resume the game
def toggle_pause(event):
    global game_paused
    if game_paused:
        game_paused = False
        play_sound('resume.wav')
    else:
        game_paused = True
        play_sound('pause.wav')

# Game loop function
def game_loop():
    if not game_paused:
        update_snake()
        move_enemy_snake()
    root.after(speed, game_loop)

# Bind the arrow keys to change the snake's direction
root.bind("<Left>", change_direction)
root.bind("<Right>", change_direction)
root.bind("<Up>", change_direction)
root.bind("<Down>", change_direction)

# Pause the game with the space key
root.bind("<space>", toggle_pause)

# Start the game
generate_food()
generate_obstacles()
generate_moving_obstacles()
generate_power_ups()  # Corrected here
draw_snake()
game_loop()

# Run the Tkinter event loop
root.mainloop()
