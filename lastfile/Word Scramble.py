import tkinter as tk
import random

class WordScrambleGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Word Scramble Game")
        self.root.geometry("700x600")
        self.root.configure(bg="#4b967c")
        self.root.resizable(False, False)

        # List sa mga words(EASY,MEDIUM,UG HARD)
        self.words_easy = ['cat', 'dog', 'sun', 'hat', 'pen', 'cup', 'ant', 'bed', 'egg', 'fish']
        self.words_medium = ['apple', 'table', 'water', 'happy', 'green', 'music', 'paper', 'light', 'house', 'plant']
        self.words_hard = ['elephant', 'mountain', 'beautiful', 'adventure',
                           'sunshine', 'keyboard', 'mystery', 'calendar', 'dinosaur', 'hospital']


        self.current_words = []
        self.current_level = 0
        self.lives = 3
        self.current_word = ''
        self.scrambled_word = ''
        self.try_again_btn = None

        # FRAME sa mga pages
        self.menu_frame = tk.Frame(root, bg="#238579")
        self.difficulty_frame = tk.Frame(root, bg="#4b967c")
        self.game_frame = tk.Frame(root, bg="#4b967c")

        self.create_menu_page()
        self.create_difficulty_page()
        self.create_game_page()

        self.menu_frame.pack(fill='both', expand=True)


#first pages
    def create_menu_page(self):
        for widget in self.menu_frame.winfo_children():
            widget.destroy()

        title = tk.Label(self.menu_frame, text="Welcome \n to \n Word Scramble Game",
                         font=("Arial Black", 28, "bold"), bg="#238579", fg="white")
        title.pack(pady=140)

        play_btn = tk.Button(self.menu_frame, text="Play a Game",
                             font=("Arial", 20, "bold"), bg="#1b5e20", fg="white",
                             width=15, height=2, command=self.show_difficulty_page)
        play_btn.pack(side='bottom', pady=20)



#2nd pages
    def create_difficulty_page(self):
        for widget in self.difficulty_frame.winfo_children():
            widget.destroy()

        title = tk.Label(self.difficulty_frame, text="Select Mode",
                         font=("Arial", 28, "bold"), bg="#4b967c", fg="white")
        title.pack(pady=50)

        btn_frame = tk.Frame(self.difficulty_frame, bg="#4b967c")
        btn_frame.pack()


        # Sa easy na button
        easy_btn = tk.Button(btn_frame, text="Easy", font=("Arial", 18), width=12,
                             bg="#388e3c", fg="white", command=lambda: self.start_game('easy'))
        easy_btn.grid(row=0, column=0, padx=20, pady=10)

        #Sa medium na Button
        medium_btn = tk.Button(btn_frame, text="Medium", font=("Arial", 18), width=12,
                               bg="#fbc02d", fg="black", command=lambda: self.start_game('medium'))
        medium_btn.grid(row=0, column=1, padx=20, pady=10)

        #sa Hard na button
        hard_btn = tk.Button(btn_frame, text="Hard", font=("Arial", 18), width=12,
                             bg="#d32f2f", fg="white", command=lambda: self.start_game('hard'))
        hard_btn.grid(row=0, column=2, padx=20, pady=10)

        back_btn = tk.Button(self.difficulty_frame, text="Back to Menu",
                             font=("Arial", 14), command=self.show_menu)
        back_btn.pack(pady=30)

#Last page
    def create_game_page(self):
        for widget in self.game_frame.winfo_children():
            widget.destroy()

        self.lives_label = tk.Label(self.game_frame, text="Lives: 3",
                                    font=("Arial", 20, "bold"), bg="#4b967c", fg="white")
        self.lives_label.pack(pady=15)

        self.word_label = tk.Label(self.game_frame, text="", font=("Arial", 48, "bold"),
                                   bg="#4b967c", fg="yellow")
        self.word_label.pack(pady=40)

        self.guess_entry = tk.Entry(self.game_frame, font=("Arial", 24), justify='center', width=12)
        self.guess_entry.pack(pady=10)
        self.guess_entry.bind('<Return>', lambda e: self.check_guess())

        self.submit_btn = tk.Button(self.game_frame, text="Submit Guess",
                                    font=("Arial", 18), command=self.check_guess)
        self.submit_btn.pack(pady=10)

        self.feedback_label = tk.Label(self.game_frame, text="", font=("Arial", 18, "italic"),
                                       bg="#4b967c", fg="white")
        self.feedback_label.pack(pady=20)

        btn_frame = tk.Frame(self.game_frame, bg="#4b967c")
        btn_frame.pack(pady=10)

        self.reset_btn = tk.Button(btn_frame, text="Shuffle Words", font=("Arial", 14),
                                   command=self.reset_game)
        self.reset_btn.grid(row=0, column=0, padx=15)

        self.back_btn = tk.Button(btn_frame, text="Back to Select Mode", font=("Arial", 14),
                                  command=self.show_difficulty_page)
        self.back_btn.grid(row=0, column=1, padx=15)

    def show_menu(self):
        self.game_frame.pack_forget()
        self.difficulty_frame.pack_forget()
        self.menu_frame.pack(fill='both', expand=True)

    def show_difficulty_page(self):
        self.menu_frame.pack_forget()
        self.game_frame.pack_forget()
        self.difficulty_frame.pack(fill='both', expand=True)

    def start_game(self, difficulty):
        if difficulty == 'easy':
            self.current_words = self.words_easy.copy()
        elif difficulty == 'medium':
            self.current_words = self.words_medium.copy()
        else:
            self.current_words = self.words_hard.copy()

        random.shuffle(self.current_words)
        self.current_level = 0
        self.lives = 3
        self.lives_label.config(text=f"Lives: {self.lives}")
        self.feedback_label.config(text="")
        self.guess_entry.config(state='normal')
        self.submit_btn.config(state='normal')
        self.guess_entry.delete(0, tk.END)
        self.guess_entry.focus()

        self.menu_frame.pack_forget()
        self.difficulty_frame.pack_forget()
        self.game_frame.pack(fill='both', expand=True)

        self.set_next_word()

    def scramble_word(self, word):
        letters = list(word)
        scrambled = word
        while scrambled == word:
            random.shuffle(letters)
            scrambled = ''.join(letters)
        return scrambled

    def set_next_word(self):
        # walaon ang try again button
        if self.try_again_btn:
            self.try_again_btn.destroy()
            self.try_again_btn = None

        if self.current_level >= len(self.current_words):
            self.feedback_label.config(text="🎉 Congratulations! You completed all words! 🎉")
            self.word_label.config(text="")
            self.guess_entry.config(state='disabled')
            self.submit_btn.config(state='disabled')
            return

        self.current_word = self.current_words[self.current_level]
        self.scrambled_word = self.scramble_word(self.current_word)
        self.word_label.config(text=self.scrambled_word)
        self.guess_entry.delete(0, tk.END)
        self.guess_entry.focus()
        self.feedback_label.config(text="")

    def check_guess(self):
        guess = self.guess_entry.get().strip().lower()
        if not guess:
            self.feedback_label.config(text="Please enter a guess!")
            return

        if guess == self.current_word.lower():
            self.feedback_label.config(text="✅ Correct! Moving to next word.")
            self.current_level += 1
            self.set_next_word()
        else:
            self.lives -= 1
            if self.lives > 0:
                self.lives_label.config(text=f"Lives: {self.lives}")
                self.feedback_label.config(text=f"❌ Wrong! Try again. Lives left: {self.lives}")
                self.guess_entry.delete(0, tk.END)
                self.guess_entry.focus()
            else:
                self.lives_label.config(text="Lives: 0")
                self.feedback_label.config(text=f"💀 Game Over! The word was '{self.current_word}'")
                self.word_label.config(text=self.current_word)  # Show correct word
                self.guess_entry.delete(0, tk.END)
                self.guess_entry.config(state='disabled')
                self.submit_btn.config(state='disabled')


                if not self.try_again_btn:
                    self.try_again_btn = tk.Button(self.game_frame, text="Try Again",
                                                  font=("Arial", 14, "bold"), bg="#1976d2", fg="white",
                                                  command=self.try_again_same_word)
                    self.try_again_btn.pack(pady=10)

    def try_again_same_word(self):

        self.lives = 3
        self.lives_label.config(text=f"Lives: {self.lives}")
        self.feedback_label.config(text="Try guessing the same word again!")
        self.guess_entry.config(state='normal')
        self.submit_btn.config(state='normal')
        self.guess_entry.delete(0, tk.END)
        self.guess_entry.focus()

        # ibalik ang scramble word
        self.scrambled_word = self.scramble_word(self.current_word)
        self.word_label.config(text=self.scrambled_word)

        # para mawala ang button
        if self.try_again_btn:
            self.try_again_btn.destroy()
            self.try_again_btn = None

    def reset_game(self):
        self.current_level = 0
        self.lives = 3
        self.lives_label.config(text=f"Lives: {self.lives}")
        self.feedback_label.config(text="")
        self.guess_entry.config(state='normal')
        self.submit_btn.config(state='normal')
        self.guess_entry.delete(0, tk.END)
        self.guess_entry.focus()
        self.set_next_word()


if __name__ == "__main__":
    root = tk.Tk()
    app = WordScrambleGame(root)
    root.mainloop()

