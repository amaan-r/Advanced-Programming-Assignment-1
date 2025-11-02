import tkinter as tk
import random

current_punchline = ""

jokes = []
with open('EXERCISE 2 - Alexa-tell-me-a-joke/randomJokes.txt') as f:
    for line in f:
        if "?" in line:
            setup , punchline = line.split('?', 1)
            jokes.append((setup + '?' , punchline))

def setup_function():
    global current_punchline
    user_input = input.get()
    if user_input.casefold() == 'alexa tell me a joke':
        setup, punchline = random.choice(jokes)
        current_punchline = punchline
        setupLabel.config(text=setup)
        punchlineLabel.config(text='')
    else:
        setupLabel.config(text="Type 'Alexa tell me a joke' for another joke")
        punchlineLabel.config(text='')
    input.delete(0, 'end')

def punchline_function():
    punchlineLabel.config(text=current_punchline)

root=tk.Tk()
root.title('Ask Alexa a joke')
root.geometry('400x250')
instruction=tk.Label(root,text="Enter 'Alexa tell me a joke' for the joke", wraplength=300, font=('bold', 13))
instruction.pack(pady=15)
input =tk.Entry(root, width=30)
input.pack(pady=5)
setupButton=tk.Button(root,command=setup_function,text='Enter', width=20)
setupButton.pack(pady=10)
punchlineButton=tk.Button(root, command=punchline_function,text='Show Punchline', width=20)
punchlineButton.pack(pady=10)
setupLabel=tk.Label(root,text="",font=('bold', 12))
setupLabel.pack()
punchlineLabel=tk.Label(root, text="",font=('bold',12))
punchlineLabel.pack()
root.mainloop()