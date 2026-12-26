
import tkinter as tk
from tkinter import messagebox
import random

# ---------------- APPLICATION SETTINGS ----------------

BG = "#101827"
PANEL = "#1D2A3D"
ACCENT = "#38BDF8"
WHITE = "#FFFFFF"
GREEN = "#22C55E"
RED = "#EF4444"
MUTED = "#AAB8CA"

questions = {
    "Easy": [
        {
            "question": "Which language is used in this application?",
            "options": ["Java", "Python", "C++", "HTML"],
            "answer": "Python"
        },
        {
            "question": "How many days are there in a week?",
            "options": ["5", "6", "7", "8"],
            "answer": "7"
        },
        {
            "question": "Which device is used to type?",
            "options": ["Monitor", "Keyboard", "Speaker", "Mouse"],
            "answer": "Keyboard"
        },
        {
            "question": "What does CPU stand for?",
            "options": [
                "Central Processing Unit",
                "Computer Personal Unit",
                "Central Program Utility",
                "Control Processing User"
            ],
            "answer": "Central Processing Unit"
        },
        {
            "question": "Which one is an input device?",
            "options": ["Monitor", "Printer", "Mouse", "Speaker"],
            "answer": "Mouse"
        }
    ],

    "Medium": [
        {
            "question": "What does RAM stand for?",
            "options": [
                "Read Access Memory",
                "Random Access Memory",
                "Run Access Memory",
                "Real Active Memory"
            ],
            "answer": "Random Access Memory"
        },
        {
            "question": "Which company developed Python?",
            "options": ["Microsoft", "Apple", "Python Software Foundation", "Google"],
            "answer": "Python Software Foundation"
        },
        {
            "question": "Which number is a prime number?",
            "options": ["9", "15", "17", "21"],
            "answer": "17"
        },
        {
            "question": "What does HTML stand for?",
            "options": [
                "Hyper Text Markup Language",
                "High Text Machine Language",
                "Hyper Tool Multi Language",
                "Home Text Markup Language"
            ],
            "answer": "Hyper Text Markup Language"
        },
        {
            "question": "Which part is called the brain of a computer?",
            "options": ["RAM", "CPU", "Hard Disk", "Keyboard"],
            "answer": "CPU"
        }
    ],

    "Hard": [
        {
            "question": "What is the binary equivalent of decimal 10?",
            "options": ["1001", "1010", "1100", "1110"],
            "answer": "1010"
        },
        {
            "question": "Which data structure follows FIFO?",
            "options": ["Stack", "Queue", "Tree", "Graph"],
            "answer": "Queue"
        },
        {
            "question": "What is the time complexity of binary search?",
            "options": ["O(n)", "O(n²)", "O(log n)", "O(1)"],
            "answer": "O(log n)"
        },
        {
            "question": "Which keyword defines a function in Python?",
            "options": ["function", "define", "def", "func"],
            "answer": "def"
        },
        {
            "question": "Which protocol is used for secure web browsing?",
            "options": ["HTTP", "FTP", "HTTPS", "SMTP"],
            "answer": "HTTPS"
        }
    ]
}


class QuizMaster:

    def __init__(self, root):
        self.root = root
        self.root.title("Quiz Master")
        self.root.geometry("850x600")
        self.root.minsize(700, 500)
        self.root.configure(bg=BG)

        self.player = ""
        self.level = "Easy"
        self.score = 0
        self.current = 0
        self.time_left = 15
        self.selected = tk.StringVar()
        self.quiz_questions = []
        self.timer_id = None
        self.leaderboard = []

        self.show_home()

    def clear_screen(self):
        if self.timer_id:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None

        for widget in self.root.winfo_children():
            widget.destroy()

    def title_label(self, parent, text, size=24):
        return tk.Label(
            parent,
            text=text,
            font=("Arial", size, "bold"),
            bg=BG,
            fg=WHITE
        )

    def show_home(self):
        self.clear_screen()

        self.title_label(self.root, "QUIZ MASTER", 34).pack(pady=(65, 10))

        tk.Label(
            self.root,
            text="Test Your Knowledge • Challenge Yourself",
            font=("Arial", 13),
            bg=BG,
            fg=MUTED
        ).pack(pady=5)

        panel = tk.Frame(self.root, bg=PANEL, padx=35, pady=30)
        panel.pack(pady=30)

        tk.Label(
            panel,
            text="Enter Your Name",
            font=("Arial", 15, "bold"),
            bg=PANEL,
            fg=WHITE
        ).pack(pady=10)

        self.name_entry = tk.Entry(
            panel,
            font=("Arial", 15),
            justify="center",
            width=25
        )
        self.name_entry.pack(pady=10)

        tk.Label(
            panel,
            text="Select Difficulty",
            font=("Arial", 14),
            bg=PANEL,
            fg=WHITE
        ).pack(pady=10)

        self.level_var = tk.StringVar(value="Easy")

        for level in ["Easy", "Medium", "Hard"]:
            tk.Radiobutton(
                panel,
                text=level,
                variable=self.level_var,
                value=level,
                font=("Arial", 12),
                bg=PANEL,
                fg=WHITE,
                selectcolor=BG,
                activebackground=PANEL,
                activeforeground=WHITE
            ).pack(anchor="w")

        self.make_button(
            self.root, "START QUIZ", self.start_quiz
        ).pack(pady=12)

        self.make_button(
            self.root, "LEADERBOARD", self.show_leaderboard
        ).pack(pady=5)

        self.footer()

    def make_button(self, parent, text, command):
        return tk.Button(
            parent,
            text=text,
            command=command,
            font=("Arial", 12, "bold"),
            bg=ACCENT,
            fg=BG,
            activebackground=WHITE,
            relief="flat",
            cursor="hand2",
            padx=22,
            pady=10
        )

    def footer(self):
        tk.Label(
            self.root,
            text="CIT PROJECT | QUIZ MASTER",
            font=("Arial", 9),
            bg=BG,
            fg=MUTED
        ).pack(side="bottom", pady=12)

    def start_quiz(self):
        self.player = self.name_entry.get().strip()
        self.level = self.level_var.get()

        if not self.player:
            messagebox.showwarning(
                "Missing Name",
                "Please enter your name first!"
            )
            return

        self.quiz_questions = questions[self.level].copy()
        random.shuffle(self.quiz_questions)

        self.score = 0
        self.current = 0

        self.show_question()

    def show_question(self):
        self.clear_screen()

        if self.current >= len(self.quiz_questions):
            self.show_result()
            return

        self.selected.set("")
        self.time_left = 15

        question = self.quiz_questions[self.current]

        header = tk.Frame(self.root, bg=BG)
        header.pack(fill="x", padx=35, pady=25)

        tk.Label(
            header,
            text=f"PLAYER: {self.player}",
            bg=BG, fg=WHITE,
            font=("Arial", 12, "bold")
        ).pack(side="left")

        self.timer_label = tk.Label(
            header,
            text="Time: 15",
            bg=BG, fg=ACCENT,
            font=("Arial", 14, "bold")
        )
        self.timer_label.pack(side="right")

        tk.Label(
            self.root,
            text=f"LEVEL: {self.level.upper()}",
            bg=BG, fg=MUTED,
            font=("Arial", 12, "bold")
        ).pack(pady=5)

        tk.Label(
            self.root,
            text=f"QUESTION {self.current + 1} / {len(self.quiz_questions)}",
            bg=BG, fg=ACCENT,
            font=("Arial", 13, "bold")
        ).pack(pady=10)

        panel = tk.Frame(self.root, bg=PANEL, padx=30, pady=25)
        panel.pack(fill="x", padx=45, pady=20)

        tk.Label(
            panel,
            text=question["question"],
            font=("Arial", 16, "bold"),
            bg=PANEL,
            fg=WHITE,
            wraplength=650,
            justify="center"
        ).pack(pady=15)

        for option in question["options"]:
            tk.Radiobutton(
                panel,
                text=option,
                variable=self.selected,
                value=option,
                font=("Arial", 12),
                bg=PANEL,
                fg=WHITE,
                selectcolor=BG,
                activebackground=PANEL,
                activeforeground=WHITE,
                wraplength=600,
                anchor="w"
            ).pack(fill="x", pady=7, padx=30)

        self.make_button(
            self.root, "SUBMIT ANSWER", self.submit_answer
        ).pack(pady=20)

        self.update_timer()

    def update_timer(self):
        self.timer_label.config(
            text=f"Time: {self.time_left}"
        )

        if self.time_left <= 0:
            self.submit_answer()
            return

        self.time_left -= 1
        self.timer_id = self.root.after(
            1000, self.update_timer
        )

    def submit_answer(self):
        if self.timer_id:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None

        correct = self.quiz_questions[self.current]["answer"]
        selected = self.selected.get()

        if selected == correct:
            self.score += 10
            messagebox.showinfo(
                "Correct!",
                "Excellent! You got 10 points."
            )
        else:
            messagebox.showinfo(
                "Incorrect!",
                f"The correct answer was:\n{correct}"
            )

        self.current += 1
        self.show_question()

    def show_result(self):
        self.clear_screen()

        total = len(self.quiz_questions) * 10
        percentage = (self.score / total) * 100

        self.leaderboard.append({
            "name": self.player,
            "score": self.score,
            "level": self.level
        })

        self.title_label(
            self.root, "QUIZ COMPLETED!", 30
        ).pack(pady=50)

        panel = tk.Frame(
            self.root, bg=PANEL, padx=55, pady=30
        )
        panel.pack(pady=10)

        tk.Label(
            panel,
            text=f"Well Done, {self.player}!",
            bg=PANEL, fg=WHITE,
            font=("Arial", 20, "bold")
        ).pack(pady=10)

        tk.Label(
            panel,
            text=f"Your Score: {self.score} / {total}",
            bg=PANEL, fg=ACCENT,
            font=("Arial", 22, "bold")
        ).pack(pady=10)

        tk.Label(
            panel,
            text=f"Percentage: {percentage:.1f}%",
            bg=PANEL, fg=GREEN,
            font=("Arial", 17, "bold")
        ).pack(pady=10)

        self.make_button(
            self.root, "PLAY AGAIN", self.show_home
        ).pack(pady=15)

        self.make_button(
            self.root, "LEADERBOARD", self.show_leaderboard
        ).pack(pady=5)

        self.make_button(
            self.root, "EXIT", self.root.destroy
        ).pack(pady=5)

    def show_leaderboard(self):
        self.clear_screen()

        self.title_label(
            self.root, "LEADERBOARD", 30
        ).pack(pady=35)

        sorted_scores = sorted(
            self.leaderboard,
            key=lambda x: x["score"],
            reverse=True
        )

        if not sorted_scores:
            tk.Label(
                self.root,
                text="No scores yet. Play a quiz first!",
                bg=BG, fg=MUTED,
                font=("Arial", 14)
            ).pack(pady=30)

        for index, item in enumerate(sorted_scores[:10], 1):
            tk.Label(
                self.root,
                text=(
                    f"{index}. {item['name']}  |  "
                    f"{item['score']} points  |  "
                    f"{item['level']}"
                ),
                bg=PANEL, fg=WHITE,
                font=("Arial", 13),
                padx=20, pady=10
            ).pack(fill="x", padx=80, pady=4)

        self.make_button(
            self.root, "BACK TO HOME", self.show_home
        ).pack(pady=30)


# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":
    root = tk.Tk()
    app = QuizMaster(root)
    root.mainloop()
