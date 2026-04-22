import tkinter as tk
from tkinter import messagebox
import csv
import matplotlib.pyplot as plt
import os

def calculate_performance(marks):
    total = sum(marks)
    average = total / len(marks)
    if average >= 90:
        grade = "A+"
        performance = "Excellent"
    elif average >= 75:
        grade = "A"
        performance = "Very Good"
    elif average >= 60:
        grade = "B"
        performance = "Good"
    elif average >= 50:
        grade = "C"
        performance = "Average"
    else:
        grade = "D"
        performance = "Needs Improvement"
    return total, average, grade, performance

def save_to_csv(name, marks, total, average, grade, performance):
    file_exists = os.path.isfile('data.csv')
    with open('data.csv', 'a', newline='') as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(['Name', 'Subject1', 'Subject2', 'Subject3', 'Subject4', 'Subject5', 'Total', 'Average', 'Grade', 'Performance'])
        writer.writerow([name] + marks + [total, average, grade, performance])

def analyze():
    try:
        name = name_entry.get()
        if not name:
            raise ValueError("Name cannot be empty")
        marks = []
        for i in range(5):
            mark = float(mark_entries[i].get())
            if not (0 <= mark <= 100):
                raise ValueError(f"Mark {i+1} must be between 0 and 100")
            marks.append(mark)
        
        total, average, grade, performance = calculate_performance(marks)
        
        result_text.set(f"Total: {total}\nAverage: {average:.2f}\nGrade: {grade}\nPerformance: {performance}")
        
        save_to_csv(name, marks, total, average, grade, performance)
        
        # Optional bar chart
        subjects = ['Subject1', 'Subject2', 'Subject3', 'Subject4', 'Subject5']
        plt.bar(subjects, marks)
        plt.title(f"{name}'s Performance")
        plt.ylabel('Marks')
        plt.ylim(0, 100)
        plt.show()
        
    except ValueError as e:
        messagebox.showerror("Invalid Input", str(e))

# GUI Setup
root = tk.Tk()
root.title("Student Performance Analyzer")
root.geometry("400x400")

tk.Label(root, text="Student Name:").pack(pady=5)
name_entry = tk.Entry(root)
name_entry.pack(pady=5)

mark_entries = []
for i in range(5):
    tk.Label(root, text=f"Subject {i+1} Marks:").pack(pady=5)
    entry = tk.Entry(root)
    entry.pack(pady=5)
    mark_entries.append(entry)

tk.Button(root, text="Analyze", command=analyze).pack(pady=10)

result_text = tk.StringVar()
tk.Label(root, textvariable=result_text, justify=tk.LEFT).pack(pady=10)


root.mainloop()
