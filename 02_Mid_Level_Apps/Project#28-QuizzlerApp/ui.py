from tkinter import *
from quiz_brain import QuizBrain
THEME_COLOR = "#375362"

class QuizInterface:
    def __init__(self, quiz_brain: QuizBrain):
        self.quiz = quiz_brain
        self.window = Tk()
        self.window.title("Quizzler")
        self.window.config(bg=THEME_COLOR, padx=40, pady=40)

        self.score = Label(text=f"Score: {self.quiz.score}")
        self.score.config(fg="white", background=THEME_COLOR)
        self.score.grid(column=2, row=0, sticky="e")

        self.canvas = Canvas()
        self.canvas.config(bg="white", width=300, height=250)
        self.question_text = self.canvas.create_text(
            150,
            125,
            text="Hello",
            font=("Arial", 20, "italic"),
            width=290)
        self.canvas.grid(column=1, row=1, columnspan=2, pady=50)

        self.yes = PhotoImage(file="./images/true.png")
        self.y_button = Button(image=self.yes, highlightthickness=0, command=self.correct_answer)
        self.y_button.grid(column=2, row=2)

        self.no = PhotoImage(file="./images/false.png")
        self.x_button = Button(image=self.no, highlightthickness=0, command=self.wrong_answer)
        self.x_button.grid(column=1, row=2)

        self.get_next_question()
        self.window.mainloop()

    def get_next_question(self):
        self.canvas.config(bg="white")
        if self.quiz.still_has_questions():
            q_text = self.quiz.next_question()
            self.canvas.itemconfig(self.question_text, text=q_text)
        else:
            self.canvas.itemconfig(self.question_text,
                                   text=f"You have reached the end of the quiz!\nFinal Score: {self.quiz.score}")
            self.y_button.config(state="disabled")
            self.x_button.config(state="disabled")

    def correct_answer(self):
        result = self.quiz.check_answer("True")
        self.score.config(text=f"Score: {self.quiz.score}")
        self.give_feedback(result)

    def wrong_answer(self):
        result = self.quiz.check_answer("False")
        self.give_feedback(result)

    def give_feedback(self, result):
        if result:
            self.canvas.config(bg="green")
        else:
            self.canvas.config(bg="red")
        self.window.after(1000, self.get_next_question)


