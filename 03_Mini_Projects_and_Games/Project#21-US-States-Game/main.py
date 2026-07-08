import csv
import turtle, pandas, sys
img = "blank_states_img.gif"
sc = turtle.Screen()
sc.title("U.S. States Game")
turtle.addshape(img)
turtle.shape(img)


def get_mouse_click_coor(x, y):
     print(x, y)

turtle.onscreenclick(get_mouse_click_coor)


state_answer = turtle.textinput("Guess that state ", "What's your answer?").title()
data = pandas.read_csv("50_states.csv")
state = data["state"]
state_ = state.to_list()
x = data.x
y = data.y

guessed_states = []
missed = []
guess = True
correct = 0
while guess:
    if state_answer in state_:
        correct += 1
        i = state_.index(state_answer)
        t = turtle.Turtle()
        t.hideturtle()
        sc.tracer(0)
        t.penup()
        t.goto(x[i], y[i])
        t.write(state_answer, False, "center", ("Arial", 10, "normal"))
        guessed_states.append(state_answer)
        state_answer = turtle.textinput(f"{correct}/50 States Correct", "What's your answer?")
    elif state_answer == "exit":
        print(f"You guessed  {correct}/50 states. Congratulations!")
        missed = [n for n in state_ if n not in guessed_states]
        print("Attached is the list of the states you missed, be sure to remember them next time.")
        miss = pandas.DataFrame(missed)
        miss.to_csv("Missed_States.csv")

        sys.exit()

    else:
        state_answer = turtle.textinput(f"{correct}/50 States Correct", "What's your answer?").title()

turtle.mainloop()
