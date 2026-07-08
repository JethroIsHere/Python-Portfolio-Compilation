import random
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Define a task with a name, duration, and icon path
class Task:
    def __init__(self, name, duration, icon_path):
        self.name = name
        self.duration = duration
        self.icon_path = icon_path

    def __repr__(self):
        return f"{self.name} ({self.duration}h)"

# Initialize a list of tasks with icons
tasks = [
    Task("Studying", 3, "icons/studying.png"),
    Task("Laundry", 1, "icons/laundry.png"),
    Task("Washing dishes", 0.5, "icons/washing_dishes.png"),
    Task("Hitting the gym", 2, "icons/gym.png"),
    Task("Yoga", 1, "icons/yoga.png"),
    Task("Meditation", 0.5, "icons/meditation.png"),
    Task("Jogging", 0.5, "icons/jogging.png"),
    Task("Cooking and preparing for meals", 2, "icons/cooking.png"),
    Task("Hanging out with friends", 3, "icons/friends.png"),
    Task("Grocery", 2, "icons/grocery.png"),
    Task("Watching movies", 2, "icons/movies.png"),
    Task("Watching documentaries", 2, "icons/documentaries.png"),
    Task("Reading", 1.5, "icons/reading.png"),
    Task("Gardening", 1.5, "icons/gardening.png"),
    Task("Playing a guitar", 1, "icons/guitar.png"),
    Task("Drawing", 1, "icons/drawing.png"),
    Task("Painting", 1, "icons/painting.png"),
    Task("Writing", 1, "icons/writing.png"),
    Task("Playing video games", 1, "icons/video_games.png"),
    Task("Meditation or relaxation activities", 0.5, "icons/relaxation.png"),
    Task("Attending classes or workshops", 3, "icons/classes.png"),
    Task("Listening to music or podcasts", 1, "icons/music.png"),
    Task("Taking a nap", 1, "icons/nap.png"),
    Task("Skincare and grooming", 0.5, "icons/skincare.png"),
    Task("Dancing", 2, "icons/dancing.png"),
    Task("Singing", 1, "icons/singing.png"),
    Task("Babysitting", 1, "icons/babysitting.png"),
    Task("Learning a new skill", 2, "icons/learning_skill.png"),
    Task("Learning a new language", 2, "icons/language.png"),
    Task("Planning and organizing", 2, "icons/planning.png"),
    Task("Browsing social media or the internet", 0.5, "icons/social_media.png"),
    Task("Practicing self-care routines", 1, "icons/self_care.png"),
    Task("Attending a religious event", 1, "icons/religious_event.png"),
    Task("Working on puzzles or games", 1, "icons/puzzles.png"),
    Task("Cleaning the room/house", 1, "icons/cleaning.png"),
    Task("Grooming the pets", 0.5, "icons/pets.png"),
    Task("Shopping", 3, "icons/shopping.png"),
    Task("Playing chess", 1, "icons/chess.png"),
    Task("Playing basketball", 2, "icons/basketball.png"),
    Task("Road trip", 4, "icons/road_trip.png"),
    Task("Brisk walking", 0.5, "icons/walking.png")
]

# Objective function to evaluate the total duration of the schedule
def objective_function(schedule):
    total_duration = sum(task.duration for task in schedule)
    return abs(total_duration - 8) if total_duration <= 8 else float('inf')  # We want the total duration to be exactly or less than 8 hours

# Generate a neighbour by swapping two tasks
def generate_neighbour(schedule):
    new_schedule = schedule[:]
    i, j = random.sample(range(len(schedule)), 2)
    new_schedule[i], new_schedule[j] = new_schedule[j], new_schedule[i]
    return new_schedule

# Hill Climbing algorithm
def hill_climbing_scheduler(tasks):
    current_schedule = tasks[:]
    random.shuffle(current_schedule)
    best_schedule = current_schedule
    best_score = objective_function(current_schedule)

    while True:
        neighbour = generate_neighbour(current_schedule)
        neighbour_score = objective_function(neighbour)

        if neighbour_score < best_score:
            best_schedule = neighbour
            best_score = neighbour_score
            current_schedule = neighbour
        else:
            break  # Stop if no better neighbour is found

        # If we find a perfect schedule with exactly 8 hours, we can stop early
        if best_score == 0:
            break

    return best_schedule

def noOfHours(hours):
    try:
        best_schedule = hill_climbing_scheduler(tasks)
        total_duration = sum(task.duration for task in best_schedule)

        # Filter out tasks that fit within the total duration of exactly or less than the specified hours
        final_schedule = []
        current_duration = 0

        for task in best_schedule:
            if current_duration + task.duration <= hours:
                final_schedule.append(task)
                current_duration += task.duration

        return final_schedule, current_duration

    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {e}")
        return [], 0

def plot_pie_chart(schedule):
    labels = [task.name for task in schedule]
    sizes = [task.duration for task in schedule]

    # Create a pie chart
    fig, ax = plt.subplots()
    ax.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90)
    ax.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle.

    return fig

def run_program():
    def on_submit():
        try:
            hours = int(hours_entry.get())
            if hours < 1 or hours > 24:
                raise ValueError
            schedule, duration = noOfHours(hours)
            result_text.set(f"Best Schedule:\n" + "\n".join(str(task) for task in schedule) + f"\nTotal Duration: {duration} hours")
            display_schedule(schedule)
            plot_chart(schedule)  # Call to plot the pie chart
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a number between 1 and 24.")

    def display_schedule(schedule):
        for widget in schedule_frame.winfo_children():
            widget.destroy()
        for task in schedule:
            img = Image.open(task.icon_path)
            img = img.resize((30, 30), Image.LANCZOS)
            photo = ImageTk.PhotoImage(img)
            label = ttk.Label(schedule_frame, image=photo, text=str(task), compound=tk.LEFT, font=("Helvetica", 10))
            label.image = photo  # Keep a reference to avoid garbage collection
            label.pack(anchor='w', padx=5, pady=2)

    def plot_chart(schedule):
        # Clear any previous chart before plotting the new one
        for widget in chart_frame.winfo_children():
            widget.destroy()
        
        fig = plot_pie_chart(schedule)
        # Create a Tkinter canvas to display the matplotlib figure
        canvas = FigureCanvasTkAgg(fig, master=chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack()

    root = tk.Tk()
    root.title("Daily Task Scheduler")

    style = ttk.Style()
    style.theme_use('clam')

    # Change button style
    style.configure("TButton", background="#D9E8F5", foreground="black")

    # Add extra padding to the left and right of the question
    tk.Label(root, text="How many hours would you like to do your tasks? (1-24)", font=("Helvetica", 12)).pack(pady=10, padx=20)

    hours_entry = ttk.Entry(root, font=("Helvetica", 10))
    hours_entry.pack(pady=5)

    submit_button = ttk.Button(root, text="Submit", command=on_submit)
    submit_button.pack(pady=10)

    result_text = tk.StringVar()
    tk.Label(root, textvariable=result_text, font=("Helvetica", 10)).pack(pady=10)

    schedule_frame = ttk.Frame(root)
    schedule_frame.pack(pady=10)

    # Frame for the pie chart
    chart_frame = ttk.Frame(root)
    chart_frame.pack(pady=10)

    root.mainloop()

# Start the program
run_program()
