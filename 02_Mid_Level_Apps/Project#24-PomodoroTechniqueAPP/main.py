from math import floor
from tkinter import *
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 1
check = ""
counter = None


# ---------------------------- TIMER RESET ------------------------------- # 
def reset():
    global reps, check
    window.after_cancel(counter)
    timer.config(text="Timer", fg=GREEN)
    reps = 1
    check = ""
    check_mark.config(text=check)
    canvas.itemconfig(timer_text, text="00:00")

# ---------------------------- TIMER MECHANISM ------------------------------- # 
def start_timer():
    global reps
    work = WORK_MIN * 60
    short_break = SHORT_BREAK_MIN * 60
    long_break =LONG_BREAK_MIN * 60

    if reps % 2 == 0 and reps != 8:
        timer.config(text="Short Break", fg=RED)
        countdown(short_break)
    elif reps % 2 != 0 and reps < 8:
        timer.config(text="Work Work Work", fg=GREEN)
        countdown(work)
    elif reps == 8:
        timer.config(text="Take a long break", fg=PINK)
        countdown(long_break)
    elif reps > 8:
        window.after_cancel(counter)

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def countdown(count):
    minutes = floor(count / 60)
    seconds = round(count % 60, 2)
    for n in range(10):
        if seconds == n:
            seconds = "0" + str(n)
    if count >= 0:
        global counter
        canvas.itemconfig(timer_text, text=f"{minutes}:{seconds}")
        counter = window.after(1000, countdown, count-1)
    else:
        global reps
        global check
        if reps % 2 == 0:
            check+= "✔"
            check_mark.config(text=check)
        reps +=1
        start_timer()


# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Pomodoro")
# window.minsize(500, 500)
window.config(bg=YELLOW,padx=90, pady=90)


timer = Label(text="Timer")
timer.config(fg=GREEN, bg=YELLOW, font=(FONT_NAME, 50, "normal"))
timer.grid(column=1, row=0)

canvas = Canvas(bg=YELLOW,width=200, height=224, highlightthickness=0)
tomato = PhotoImage(file="tomato.png")
canvas.create_image(100, 112, image=tomato)
timer_text = canvas.create_text(102,130, text="00:00", fill=YELLOW, font=(FONT_NAME, 35, "bold"))
canvas.grid(column=1, row=1)

start = Button(text="START", highlightthickness=0, command=start_timer)
start.grid(column=0, row=3)

check_mark = Label()
check_mark.config(fg=GREEN, bg=YELLOW, font=("", 12))
check_mark.grid(column=1, row=4)

reset = Button(text="RESET", highlightthickness=0, command=reset)
reset.grid(column=3, row=3)


window.mainloop()