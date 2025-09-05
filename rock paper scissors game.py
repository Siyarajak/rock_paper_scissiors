import tkinter as tk
import random
from PIL import Image, ImageTk
import pygame   # For sound
import sys, os   # For resource handling

# 📂 Function to find resources when bundled with PyInstaller
def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        base_path = sys._MEIPASS   # PyInstaller stores files here
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# 🎵 Initialize pygame mixer for sounds
pygame.mixer.init()

# Load sounds
win_sound = resource_path("win.mp3")
lose_sound = resource_path("lose.mp3")
draw_sound = resource_path("draw.mp3")

# 🪟 Tkinter window setup (must come BEFORE loading images)
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("550x650")
root.config(bg="#1e3c72")

# Function to load and resize images
def load_image(path, size=(120,120)):
    img = Image.open(path)
    img = img.resize(size, Image.LANCZOS)
    return ImageTk.PhotoImage(img, master=root)   # attach to root

# 🎨 Load images (now using resource_path)
logo_img = load_image(resource_path("logo.png"), (150,150))
rock_img = load_image(resource_path("rock.png"))
paper_img = load_image(resource_path("paper.png"))
scissors_img = load_image(resource_path("scissors.png"))

choices = ["Rock", "Paper", "Scissors"]
images = [rock_img, paper_img, scissors_img]

# Score tracking
user_score = 0
comp_score = 0
draws = 0

def play(user_choice):
    global user_score, comp_score, draws

    computer_choice = random.randint(0, 2)

    # Decide winner
    if user_choice == computer_choice:
        result = "It's a Draw 🤝"
        draws += 1
        pygame.mixer.Sound(draw_sound).play()
    elif (user_choice == 0 and computer_choice == 2) or \
         (user_choice == 1 and computer_choice == 0) or \
         (user_choice == 2 and computer_choice == 1):
        result = "You Win 🎉"
        user_score += 1
        pygame.mixer.Sound(win_sound).play()
    else:
        result = "Computer Wins 🤖"
        comp_score += 1
        pygame.mixer.Sound(lose_sound).play()

    # Update choice images
    user_choice_label.config(image=images[user_choice])
    comp_choice_label.config(image=images[computer_choice])

    # Update result + scores
    result_label.config(text=result)
    score_label.config(text=f"You: {user_score} | Computer: {comp_score} | Draws: {draws}")

# 🎮 Title
heading = tk.Label(root, text="Rock Paper Scissors", font=("Arial", 22, "bold"), fg="white", bg="#1e3c72")
heading.pack(pady=10)

# 🖼️ Logo
logo_label = tk.Label(root, image=logo_img, bg="#1e3c72")
logo_label.pack(pady=10)

# 🎛️ Buttons for choices
button_frame = tk.Frame(root, bg="#1e3c72")
button_frame.pack(pady=10)

rock_btn = tk.Button(button_frame, image=rock_img, command=lambda: play(0))
rock_btn.grid(row=0, column=0, padx=15)

paper_btn = tk.Button(button_frame, image=paper_img, command=lambda: play(1))
paper_btn.grid(row=0, column=1, padx=15)

scissors_btn = tk.Button(button_frame, image=scissors_img, command=lambda: play(2))
scissors_btn.grid(row=0, column=2, padx=15)

# 🎯 Choices display
choices_frame = tk.Frame(root, bg="#1e3c72")
choices_frame.pack(pady=20)

user_choice_label = tk.Label(choices_frame, bg="#1e3c72")
user_choice_label.grid(row=0, column=0, padx=30)

comp_choice_label = tk.Label(choices_frame, bg="#1e3c72")
comp_choice_label.grid(row=0, column=1, padx=30)

# 📝 Result text
result_label = tk.Label(root, text="Make your move!", font=("Arial", 16, "bold"), fg="yellow", bg="#1e3c72")
result_label.pack(pady=20)

# 📊 Scoreboard
score_label = tk.Label(root, text="You: 0 | Computer: 0 | Draws: 0", font=("Arial", 14, "bold"), fg="white", bg="#1e3c72")
score_label.pack(pady=10)

# 🚀 Run the app
root.mainloop()
