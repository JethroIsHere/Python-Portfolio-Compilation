from tkinter import *
from tkinter import messagebox
import pandas
import random
import os

BACKGROUND_COLOR = "#B1DDC6"

modified = "./data/words_to_learn.csv"
default_file_path = "./data/french_words.csv"

# Load data with error handling
def load_data():
    try:
        if os.path.exists(modified):
            data = pandas.read_csv(modified)
        else:
            data = pandas.read_csv(default_file_path)
        return {row.iloc[0]: row.iloc[1] for (_, row) in data.iterrows()}
    except FileNotFoundError:
        messagebox.showerror("Error", "CSV file not found.")
        return {}
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {e}")
        return {}

# Initialize data
data_dict = load_data()
if not data_dict:
    exit()

# Globals to track current card and shown English
current_word = None
english_shown = None

# Helper to pick a random French word
def next_word():
    return random.choice(list(data_dict.keys())) if data_dict else None

# Switch card to show English translation
def switch():
    canvas.itemconfig('card_image', image=back)
    canvas.itemconfig(text_item, text=english_shown, fill="white")
    canvas.itemconfig(text_title, text="English", fill="white")

# Flash a red overlay when answer is invalid
def flash_red():
    canvas.create_rectangle(0, 0, 800, 526, fill='red', stipple='gray50', tag='flash', outline='')
    window.after(300, lambda: canvas.delete('flash'))

# Handle check button: validate pairing
def check():
    global current_word, english_shown
    # If still showing French side, indicate wrong and don't advance
    if canvas.itemcget(text_title, 'text') == 'French':
        flash_red()
        return
    # Validate match
    correct = data_dict.get(current_word)
    if english_shown != correct:
        flash_red()
        window.after(300, next_card)
        return
    # Correct: remove word and proceed
    data_dict.pop(current_word, None)
    save_progress()
    next_card()

# Handle wrong button: skip to next card
def cross():
    next_card()

# Prepare and show next card (French front, random English back)
def next_card():
    global current_word, english_shown
    current_word = next_word()
    if not current_word:
        messagebox.showinfo("Done", "You've learned all words!")
        window.quit()
        return
    # Random English for back
    english_shown = random.choice(list(data_dict.values()))
    # Show French front
    canvas.itemconfig('card_image', image=front)
    canvas.itemconfig(text_item, text=current_word, fill="black")
    canvas.itemconfig(text_title, text="French", fill="black")
    window.after(3000, switch)

# Save progress to CSV
def save_progress():
    df = pandas.DataFrame(data_dict.items(), columns=["French", "English"])
    df.to_csv(modified, index=False)

# --- UI Setup ---
window = Tk()
window.title("Language Flashcard App")
window.config(bg=BACKGROUND_COLOR, padx=50, pady=10)

canvas = Canvas(window, width=800, height=526, bg=BACKGROUND_COLOR, highlightthickness=0)
canvas.grid(column=1, row=1, columnspan=3)

# Load images with error handling
try:
    front = PhotoImage(file="./images/card_front.png")
    back = PhotoImage(file="./images/card_back.png")
    wrong_img = PhotoImage(file="./images/wrong.png")
    right_img = PhotoImage(file="./images/right.png")
except Exception as e:
    messagebox.showerror("Error", f"Image loading failed: {e}")
    window.quit()

# Canvas items
canvas.create_image(400, 263, image=front, tag='card_image')
text_title = canvas.create_text(400, 150, text="", font=("Arial", 40, "italic"))
text_item = canvas.create_text(400, 263, text="", font=("Arial", 60, "bold"))

# Buttons
wrong_button = Button(window, image=wrong_img, highlightthickness=0, command=cross, bg=BACKGROUND_COLOR)
wrong_button.grid(column=1, row=2)

right_button = Button(window, image=right_img, highlightthickness=0, command=check, bg=BACKGROUND_COLOR)
right_button.grid(column=3, row=2)

# Start first card
next_card()

window.mainloop()
