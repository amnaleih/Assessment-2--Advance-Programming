import tkinter as tk
import requests
import html
import random

# GLOBAL SCORE
score = 0

# Category mapping 
categories = {
    "General Knowledge": "9",
    "Science & Nature": "17",
    "Sports": "21"
}

# Fetch the questions from API
def get_question(category_id, difficulty):
    url = f"https://opentdb.com/api.php?amount=1&type=multiple&category={category_id}&difficulty={difficulty}"
    data = requests.get(url).json()
    result = data["results"][0]

    question = html.unescape(result["question"])
    correct = html.unescape(result["correct_answer"])
    incorrect = [html.unescape(ans) for ans in result["incorrect_answers"]]

    return question, correct, incorrect

# Loads the new questions
def load_question():
    global correct_answer

    category_name = category_var.get()
    category_id = categories[category_name]  # convert name → ID
    difficulty = difficulty_var.get()

    question, correct_answer, incorrect_answers = get_question(category_id, difficulty)

    answers = incorrect_answers + [correct_answer]
    random.shuffle(answers)

    question_label.config(text=question)

    for i in range(4):
        buttons[i].config(text=answers[i], bg="#ffffff")

# Checks the answer
def check_answer(button):
    global score

    if button.cget("text") == correct_answer:
        button.config(bg="#567536")  
        score += 1
        score_label.config(text=f"Score: {score}")
    else:
        button.config(bg="#FF6347")  

# Hover effects
def on_enter(e):
    e.widget['background'] = "#d1e0ff"

def on_leave(e):
    e.widget['background'] = "#ffffff"

# GUI Application
root = tk.Tk()
root.title("Trivia Quiz")
root.geometry("400x350")
root.config(bg="#f0f8ff")

title_label = tk.Label(root, text="Trivia Challenge!",
                       font=("Garamond", 16, "bold"), bg="#f0f8ff", fg="#333")
title_label.pack(pady=10)

# Category Selection
category_var = tk.StringVar(value="General Knowledge")

category_label = tk.Label(root, text="Choose Category:", font=("Garamond", 12), bg="#f0f8ff")
category_label.pack()

category_menu = tk.OptionMenu(
    root,
    category_var,
    *categories.keys()
)
category_menu.pack(pady=5)

# Difficulty Level Selection
difficulty_var = tk.StringVar(value="easy")

difficulty_label = tk.Label(root, text="Choose Difficulty:", font=("Garamond", 12), bg="#f0f8ff")
difficulty_label.pack()

difficulty_menu = tk.OptionMenu(root, difficulty_var, "easy", "medium", "hard")
difficulty_menu.pack(pady=5)

# Question Label
question_label = tk.Label(root, text="Loading question...", wraplength=600,
                          font=("Garamond", 16), bg="#f0f8ff")
question_label.pack(pady=20)

# Answer Buttons
buttons = []
for i in range(4):
    btn = tk.Button(root, text="", font=("Garamond", 14), width=30, height=2, bg="#ffffff",
                    command=lambda b=i: check_answer(buttons[b]))
    btn.pack(pady=5)

    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)

    buttons.append(btn)

# Score Label
score_label = tk.Label(root, text="Score: 0", font=("Garamond", 12, "bold"), bg="#f0f8ff")
score_label.pack(pady=10)

# Next Question Button
next_btn = tk.Button(root, text="Next Question", font=("Garamond", 12, "bold"),
                     bg="#87CEFA", command=load_question)
next_btn.pack(pady=20)

load_question()

root.mainloop()



