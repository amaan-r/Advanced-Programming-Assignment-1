import tkinter as tk
import random

#global variables for tracking progression
score = 0
total_questions = 0
difficulty_level = 1
correct_answers = 0
attempts = 2

root = tk.Tk()
root.title("Maths Quiz")
root.geometry("350x350")
main_window = tk.Frame(root, bg='black')
main_window.pack(expand=True , fill='both')

def clear():
    for window in main_window.winfo_children():
        window.destroy()

def displayMenu():
    clear()
    tk.Label(main_window, text="Maths Quiz", font=('bold', 24), fg='white', bg='black').pack(pady=30)
    def difficulty_button(level, text):
        def start():
            start_quiz(level)
        tk.Button(main_window, text=text, width=20, command=start).pack(pady=10)
    difficulty_button(1,'Easy')
    difficulty_button(2,'Moderate')
    difficulty_button(3,'Advanced')
    tk.Button(main_window, text="Exit", height=2,width=25,command=root.destroy).pack(pady=20)

displayMenu()

def difficulty(level):
    return {1: (1, 9), 2: (10, 99), 3: (1000, 9999)}.get(level)

def start_quiz(level):
    global difficulty_level,total_questions,score
    difficulty_level = level
    score = 0
    total_questions = 0
    questions()

def questions():
    global total_questions,correct_answers, attempts
    if total_questions == 10:
        return displayResults()
    total_questions += 1
    attempts = 2
    min_value, max_value = difficulty(difficulty_level)
    a, b =randomInt(min_value,max_value)
    correct_answers = decideOperation(a,b)

def randomInt(min_value, max_value):
    a = random.randint(min_value, max_value)
    b = random.randint(min_value, max_value)
    return a, b

def decideOperation(a,b):
    global correct_answers
    op = random.choice(['+', '-'])
    if op == '-' and b > a:
        a, b = b, a
    correct_answers = a + b if op == '+' else a - b
    displayProblem(f"{a} {op} {b} = ?")
    return correct_answers


def displayProblem(problem):
    clear()
    tk.Label(main_window, text=f"Question {total_questions}/10",  bg='black',fg='white').pack(pady=10)
    tk.Label(main_window, text=f"Score: {score}",fg='white', bg='black').pack(pady=5)
    tk.Label(main_window, text=problem, font=('bold',20), fg='white',bg='black').pack(pady=20)
    entry = tk.Entry(main_window)
    entry.pack()
    feedback = tk.Label(main_window, bg='black')
    feedback.pack(pady=10)

    def isCorrect():
        global score, attempts
        answer = entry.get()
        if int(answer) == correct_answers:
            gained = 10 if attempts == 2 else 5
            score += gained
            feedback.config(text=f"Correct! (+{gained})",fg='green')
            root.after(1000, questions)
        else:
            attempts -= 1
            if attempts > 0:
                feedback.config(text="Incorrect, try again.",  fg='red')
                entry.delete(0, tk.END)
            else:
                feedback.config(text=f"Incorrect answer again. {correct_answers}", fg='red' )
                root.after(1000, questions)

    tk.Button(main_window, text="Submit",width=20, height=2 ,command=isCorrect).pack(pady=5)


def displayResults():
    clear()
    grade = [
        (90,"A+", 'green'), (80,"A",'blue'), (70,"B",'orange'), (60, "C",'orange' ), (0, "D",'red'),
    ]
    percent = score
    for cutoff, text, color in grade:
        if percent >= cutoff:
            grade_color,grade = color,text
            break

    tk.Label(main_window, text="Quiz Complete!", font=('Arial', 18, 'bold'),
             fg='white', bg='black').pack(pady=10)
    tk.Label(main_window, text=f"Final Score: {score}/100", fg='white', bg='black').pack(pady=5)
    tk.Label(main_window, text=f"Grade: {grade}", fg=grade_color, bg='black', font=('Arial', 14, 'bold')).pack(pady=10)

    tk.Button(main_window, text="Play Again", command=displayMenu, width=15).pack(pady=5)
    tk.Button(main_window, text="Exit", command=root.destroy, width=15).pack(pady=5)
root.mainloop()