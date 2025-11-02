import tkinter as tk
from tkinter import ttk

def student_data(filename="EXERCISE 3 - Student Manager/studentMarks.txt"):
    student_list = []
    with open(filename, "r") as file:
        for line in file:
            parts = line.strip().split(",")
            if len(parts) == 6:
                student_number = parts[0].strip()
                student_name = parts[1].strip()
                course_work_marks1 = int(parts[2]) 
                course_work_marks2 = int(parts[3]) 
                course_work_marks3 = int(parts[4])
                exam_marks = int(parts[5])
                coursework_total_marks = course_work_marks1 + course_work_marks2 + course_work_marks3
                student = {
                        "number": student_number,"name": student_name,"course_work_marks1": course_work_marks1,"course_work_marks2": course_work_marks2,
                        "course_work_marks3": course_work_marks3,"coursework": coursework_total_marks,"exam": exam_marks
                }
                student_list.append(student)
    return student_list

def percentages(coursework, exam):
    total_marks = coursework + exam
    percentage = (total_marks / 160) * 100
    return percentage
def grades(percentage):
    if percentage >= 70:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 50:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "F"

def formatting_student_data(student):
    percent = percentages(student["coursework"], student["exam"])
    grade = grades(percent)
    formatted_percent = f"{percent}"
    separation_line = "-" * 50
    details = ""
    details += "Name: " + student['name'] + "\n"
    details += "Student Number: " + student['number'] + "\n"
    details += "Coursework 1: " + str(student['course_work_marks1']) + "\n"
    details += "Coursework 2: " + str(student['course_work_marks2']) + "\n"
    details += "Coursework 3: " + str(student['course_work_marks3']) + "\n"
    details += "Total Coursework Marks: " + str(student['coursework']) + "\n"
    details += "Exam Mark: " + str(student['exam']) + "\n"
    details += "Overall Percentage: " + formatted_percent + "%\n"
    details += "Grade: " + grade + "\n"
    details += separation_line + "\n"
    return details



def view_all_students():
    text_all.config(state='normal')
    text_all.delete("1.0", tk.END)
    total_percentage= 0
    student_count = len(students)
    for current_student in students:
        info_string = formatting_student_data(current_student)
        text_all.insert(tk.END, info_string)
        student_percent = percentages(current_student["coursework"], current_student["exam"])
        total_percentage += student_percent
    if student_count > 0:
        total_average = total_percentage / student_count
        total = f"\n Total Students: {student_count}"
        average = f"\n Average Percentage: {total_average}% \n"
        text_all.insert(tk.END, average)
        text_all.insert(tk.END, total)
    text_all.config(state='disabled')
#developed using gemini AI
#prompt: Generate all student records, and calculate and show the class' total student count with total average percentage


def view_individual_student(event=None):
    text_individual.config(state='normal')
    text_individual.delete("1.0", tk.END)
    selected_name = combo_students.get()
    for student in students:
        if student["name"] == selected_name:
            info = formatting_student_data(student)
            text_individual.insert(tk.END, info)
            text_individual.config(state='disabled')
            return

def highest_student_percentage(highest_record):
    return percentages(highest_record["coursework"], highest_record["exam"])

def show_highest_score():
    text_highest_score.config(state='normal')
    text_highest_score.delete("1.0", tk.END)
    top_student = max(students, key=highest_student_percentage)
    info = formatting_student_data(top_student)
    text_highest_score.insert(tk.END, info)
    text_highest_score.config(state='disabled')


def lowest_student_percentage(lowest_record):
    return percentages(lowest_record["coursework"],lowest_record["exam"])

def show_lowest_score():
    text_lowest_score.config(state='normal')
    text_lowest_score.delete("1.0", tk.END)
    low_student = min(students, key=lowest_student_percentage)
    info = formatting_student_data(low_student)
    text_lowest_score.insert(tk.END, info)
    text_lowest_score.config(state='disabled')

root = tk.Tk()
root.title("Student Manager")
root.geometry("600x450")
students =student_data("EXERCISE 3 - Student Manager/studentMarks.txt")
notebook = ttk.Notebook(root)
notebook.pack()

tab_all = ttk.Frame(notebook)
notebook.add(tab_all, text="All Students")
btn_all = tk.Button(tab_all, text="View All Student Records", command=view_all_students)
btn_all.pack(pady=5)
text_all = tk.Text(tab_all, wrap="word", width=60, height=20, font=('bold', 11))
text_all.pack(padx=10, pady=10)
tab_individual = ttk.Frame(notebook)


notebook.add(tab_individual, text="View Individual Student Record")
label_select = tk.Label(tab_individual, text="Select a student:")
label_select.pack(pady=5)
combo_students = ttk.Combobox(tab_individual, values=[name["name"] for name in students], state="readonly", width=40)
combo_students.pack(pady=5)
combo_students.bind("<<ComboboxSelected>>", view_individual_student)
text_individual = tk.Text(tab_individual, wrap="word",width=60, height=20,font=('bold', 11))
text_individual.pack(padx=10, pady=10)

tab_highest_score = ttk.Frame(notebook)
notebook.add(tab_highest_score, text="Highest Score")
btn_highest_score = tk.Button(tab_highest_score, text="Show Highest Score", command=show_highest_score)
btn_highest_score.pack(pady=10)
text_highest_score = tk.Text(tab_highest_score,font=('bold', 11), wrap="word", width=60, height=20)
text_highest_score.pack()

tab_lowest_score = ttk.Frame(notebook)
notebook.add(tab_lowest_score, text="Lowest Score")
btn_lowest_score = tk.Button(tab_lowest_score, text="Show Lowest Score",command=show_lowest_score)
btn_lowest_score.pack(pady=10)
text_lowest_score = tk.Text(tab_lowest_score, wrap="word", height=20,width=60, font=('bold', 11))
text_lowest_score.pack()
root.mainloop()