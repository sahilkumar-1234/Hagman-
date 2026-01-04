# import random
# import time
# import tkinter as tk
# from tkinter import messagebox

# # ================= WORD LOADER =================
# def load_words(filename="words.txt"):
#     words = {"easy": [], "medium": [], "hard": []}
#     with open(filename, "r") as f:
#         for line in f:
#             level, data = line.strip().split(":")
#             words[level] = data.split(",")
#     return words

# WORDS = load_words()

# # ================= GAME CLASS =================
# class HangmanGame:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("🔥 Hangman Game 🔥")
#         self.root.geometry("500x400")

#         self.score = 0

#         self.create_widgets()

#     def create_widgets(self):
#         self.title = tk.Label(self.root, text="HANGMAN GAME", font=("Arial", 20, "bold"), fg="red")
#         self.title.pack(pady=10)

#         self.diff = tk.StringVar(value="easy")
#         tk.OptionMenu(self.root, self.diff, "easy", "medium", "hard").pack()

#         self.word_label = tk.Label(self.root, text="", font=("Courier", 18))
#         self.word_label.pack(pady=10)

#         self.entry = tk.Entry(self.root, font=("Arial", 14))
#         self.entry.pack()
#         self.entry.bind("<Return>", self.guess)

#         self.info = tk.Label(self.root, text="", fg="blue")
#         self.info.pack()

#         self.score_label = tk.Label(self.root, text="Score: 0", fg="green")
#         self.score_label.pack()

#         self.start_btn = tk.Button(self.root, text="Start Game", command=self.start_game, bg="green", fg="white")
#         self.start_btn.pack(pady=10)

#     # ================= GAME LOGIC =================
#     def start_game(self):
#         level = self.diff.get()
#         self.ans = random.choice(WORDS[level]).lower()

#         self.pos = {}
#         for i, c in enumerate(self.ans):
#             self.pos.setdefault(c, []).append(i)

#         self.display = ["-"] * len(self.ans)
#         self.remaining = set(self.ans)
#         self.guessed = set()

#         self.life = {"easy": 7, "medium": 6, "hard": 5}[level]
#         self.start_time = time.time()

#         self.word_label.config(text=" ".join(self.display))
#         self.info.config(text=f"Lives: {self.life}")

#     def guess(self, event):
#         user = self.entry.get().lower().strip()
#         self.entry.delete(0, tk.END)

#         if not user:
#             return

#         ch = user[0]

#         if ch in self.guessed:
#             self.info.config(text="Already guessed!", fg="orange")
#             return

#         self.guessed.add(ch)

#         if ch in self.remaining:
#             for i in self.pos[ch]:
#                 self.display[i] = ch
#             self.remaining.remove(ch)
#             self.word_label.config(text=" ".join(self.display))
#             self.info.config(text="Correct!", fg="green")
#         else:
#             self.life -= 1
#             self.info.config(text=f"Wrong! Lives: {self.life}", fg="red")

#         if not self.remaining:
#             self.win()
#         elif self.life == 0:
#             self.lose()

#     def win(self):
#         t = round(time.time() - self.start_time, 2)
#         self.score += 10
#         self.score_label.config(text=f"Score: {self.score}")
#         messagebox.showinfo("🎉 YOU WON", f"Word: {self.ans}\nTime: {t}s")

#     def lose(self):
#         messagebox.showerror("💀 YOU LOST", f"Word was: {self.ans}")

# # ================= RUN =================
# root = tk.Tk()
# HangmanGame(root)
# root.mainloop()


import random
import time

# ================== GAME DATA ==================
bucket = [
    'mam',
    'meo',
    'nyc',
    'pyp',
    'mississippi',
    'committee',
    'Nadia'
]

HANGMAN_PICS = [
    """
     ------
     |    |
     |
     |
     |
     |
    --------
    """,
    """
     ------
     |    |
     |    O
     |
     |
     |
    --------
    """,
    """
     ------
     |    |
     |    O
     |    |
     |
     |
    --------
    """,
    """
     ------
     |    |
     |    O
     |   /|
     |
     |
    --------
    """,
    """
     ------
     |    |
     |    O
     |   /|\\
     |
     |
    --------
    """,
    """
     ------
     |    |
     |    O
     |   /|\\
     |   /
     |
    --------
    """,
    """
     ------
     |    |
     |    O
     |   /|\\
     |   / \\
     |
    --------
    """
]

# ================== GAME LOOP ==================
score = 0

while True:
    ans = random.choice(bucket).lower()

    # letter → positions
    pos_map = {}
    for i, ch in enumerate(ans):
        pos_map.setdefault(ch, []).append(i)

    display = ['-'] * len(ans)
    remaining = set(ans)
    guessed = set()

    life = 6
    start_time = time.time()

    print("\n🎯 NEW GAME STARTED")
    print("Word:", ''.join(display))

    # ================== MAIN GAME ==================
    while life > 0 and remaining:
        print(HANGMAN_PICS[6 - life])
        user = input("Guess a letter: ").lower().strip()

        if not user:
            print("❌ Empty input not allowed")
            continue

        user = user[0]

        if user in guessed:
            print("⚠️ Already guessed:", user)
            continue

        guessed.add(user)

        if user in remaining:
            for idx in pos_map[user]:
                display[idx] = user
            remaining.remove(user)
            print("✅ Correct:", ''.join(display))
        else:
            life -= 1
            print("❌ Wrong guess! Lives left:", life)

    # ================== RESULT ==================
    end_time = round(time.time() - start_time, 2)

    if not remaining:
        score += 10
        print("\n🎉 YOU WON!")
        print("Word:", ans)
        print("⏱️ Time taken:", end_time, "seconds")
        print("📊 Score +10")
    else:
        print(HANGMAN_PICS[-1])
        print("\n💀 YOU LOST!")
        print("Word was:", ans)
        print("⏱️ Time taken:", end_time, "seconds")

    print("🏆 Total Score:", score)

    # ================== PLAY AGAIN ==================
    again = input("\nPlay again? (y/n): ").lower().strip()
    if again != 'y':
        print("\n👋 Game Over | Final Score:", score)
        break
