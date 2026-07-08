from tkinter import *
from tkinter import messagebox
import pandas as pd
import random, os
from datetime import date, timedelta
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans


# ----------------- SM-2 and Fuzzy Utils -----------------
def sm2_update(row, quality):
    if quality < 3:
        row['repetitions'] = 0
        row['interval'] = 1
    else:
        row['repetitions'] += 1
        if row['repetitions'] == 1:
            row['interval'] = 1
        elif row['repetitions'] == 2:
            row['interval'] = 6
        else:
            row['interval'] = round(row['interval'] * row['ease'])
        row['ease'] = max(1.3, row['ease'] + (0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02)))
    row['next_review'] = date.today() + timedelta(days=row['interval'])
    return row

def levenshtein(s1, s2):
    if len(s1) < len(s2):
        return levenshtein(s2, s1)
    if not s2:
        return len(s1)
    previous_row = range(len(s2) + 1)
    for i, c1 in enumerate(s1):
        current = [i + 1]
        for j, c2 in enumerate(s2):
            insertions = previous_row[j + 1] + 1
            deletions = current[j] + 1
            substitutions = previous_row[j] + (c1 != c2)
            current.append(min(insertions, deletions, substitutions))
        previous_row = current
    return previous_row[-1]

# ----------------- Data Loading -----------------
modified_path = './data/words_to_learn.csv'
default_path = './data/french_words.csv'
if os.path.exists(modified_path):
    df = pd.read_csv(modified_path)
else:
    df = pd.read_csv(default_path)
for col, default_val in [
    ('repetitions', 0),
    ('interval', 0),
    ('ease', 2.5),
    ('next_review', date.today())
]:
    if col not in df.columns:
        df[col] = default_val
if not pd.api.types.is_datetime64_any_dtype(df['next_review']):
    try:
        df['next_review'] = pd.to_datetime(df['next_review']).dt.date
    except Exception:
        df['next_review'] = date.today()
    # filter due cards
    df = df[df['next_review'] <= date.today()].reset_index(drop=True)
    if df.empty:
        messagebox.showinfo('All Done', 'No cards due for review today!')
        exit()

# ----------------- Clustering -----------------
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df['French'])
k = min(5, len(df))
kmeans = KMeans(n_clusters=k, random_state=42).fit(X)
df['cluster'] = kmeans.labels_

# ----------------- UI -----------------
window = Tk()
window.title('Flashcards with SM-2 & Clustering')
window.config(padx=20, pady=20)

# Load and shrink card background image
try:
    original_bg = PhotoImage(file='./images/card_back.png')
    # Subsample to reduce size (e.g., half)
    card_bg = original_bg.subsample(2, 2)
except Exception as e:
    messagebox.showerror('Error', f'Cannot load card image: {e}')
    window.quit()

# Deck selection
clusters = sorted(df['cluster'].unique())
cluster_var = StringVar(window)
cluster_var.set(str(clusters[0]))
OptionMenu(window, cluster_var, *map(str, clusters), command=lambda val: choose_cluster(val, df)).grid(row=0, column=0, columnspan=2)

# Canvas for card
canvas = Canvas(window, width=card_bg.width(), height=card_bg.height())
canvas.grid(row=1, column=0, columnspan=2)
# Create image and text on canvas
canvas.create_image(card_bg.width()/2, card_bg.height()/2, image=card_bg, tag='card_image')
card_text = canvas.create_text(card_bg.width()/2, card_bg.height()/2, text='', font=('Arial', 24, 'bold'), width=card_bg.width()*0.8)

# Entry and buttons
entry = Entry(window, width=30, font=('Arial', 18))
entry.grid(row=2, column=0, columnspan=2, pady=10)
Button(window, text='Check', command=lambda: on_check(df)).grid(row=3, column=0)
Button(window, text='Skip', command=lambda: skip_card()).grid(row=3, column=1)

# State variables
df_cluster = df[df['cluster'] == clusters[0]].reset_index()
idx_list = list(df_cluster.index)
random.shuffle(idx_list)
idx = 0

# Function definitions
def choose_cluster(val, df_all):
    global df_cluster, idx_list, idx
    df_cluster = df_all[df_all['cluster'] == int(val)].reset_index()
    idx_list = list(df_cluster.index)
    random.shuffle(idx_list)
    idx = 0
    show_card()


def on_check(df_all):
    global idx
    user = entry.get().strip().lower()
    correct = df_cluster.at[idx_list[idx], 'English'].strip().lower()
    dist = levenshtein(user, correct)
    quality = 5 if (dist <= 2 or (len(correct) - dist) / max(len(correct),1) >= 0.8) else 2
    msg = 'Correct!' if quality == 5 else f"Incorrect (Ans: {correct})"
    # Update SM-2 for this card in the master df
    master_idx = df_cluster.at[idx_list[idx], 'index']
    df_all.loc[master_idx] = sm2_update(df_all.loc[master_idx], quality)
    df_all.to_csv(modified_path, index=False)
    messagebox.showinfo('Result', msg)
    idx += 1
    show_card()


def skip_card():
    global idx
    idx += 1
    show_card()


def show_card():
    entry.delete(0, END)
    if idx >= len(idx_list):
        messagebox.showinfo('Done', 'End of deck!')
        window.quit()
        return
    word = df_cluster.at[idx_list[idx], 'French']
    canvas.itemconfig(card_text, text=word)

# Start
show_card()
window.mainloop()
