import pandas as pd
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import filedialog, messagebox

# Global dataframe
df = None

# ------------------------
# LOAD FILE
# ------------------------
def load_file():
    global df
    file_path = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
    
    print("Selected file:", file_path)  # 👈 ADD THIS

    if file_path:
        df = pd.read_csv(file_path)
        print(df.head())  # 👈 ADD THIS

        text.delete(1.0, tk.END)
        text.insert(tk.END, df.head().to_string())

# ------------------------
# STATISTICS
# ------------------------
def show_stats():
    if df is None:
        messagebox.showerror("Error", "Please load a dataset first")
        return

    stats = f"""
MEAN:
{df.mean()}

MEDIAN:
{df.median()}

MODE:
{df.mode().iloc[0]}
"""
    text.delete(1.0, tk.END)
    text.insert(tk.END, stats)

# ------------------------
# GRAPHS
# ------------------------
def show_histogram():
    if df is None:
        messagebox.showerror("Error", "Load data first")
        return

    plt.figure()
    plt.hist(df["Final"], bins=[60,70,80,90,100], edgecolor='black')
    plt.title("Histogram of Final Grades")
    plt.xlabel("Final Marks")
    plt.ylabel("Frequency")
    plt.xlim(60, 100)
    plt.ylim(0, 2)
    plt.grid(True)
    plt.show()

def show_bar():
    df.mean().plot(kind='bar')
    plt.title("Average Scores")
    plt.ylabel("Marks")
    plt.xticks(rotation=0)
    plt.grid(axis='y')
    plt.show()

def show_scatter():
    if df is None:
        messagebox.showerror("Error", "Load data first")
        return

    plt.figure()
    plt.scatter(df["Attendance"], df["Final"], s=100)
    plt.xlabel("Attendance")
    plt.ylabel("Final Grades")
    plt.title("Attendance vs Final")
    plt.xlim(50, 100)
    plt.ylim(60, 100)
    plt.grid(True)
    plt.show()
# ------------------------
# UI DESIGN
# ------------------------
root = tk.Tk()
root.title("Student Performance Analytics")
root.geometry("700x500")

title = tk.Label(root, text="Student Performance Analytics System", font=("Arial", 16))
title.pack(pady=10)

frame = tk.Frame(root)
frame.pack()

btn_load = tk.Button(frame, text="Upload CSV", command=load_file)
btn_load.grid(row=0, column=0, padx=10)

btn_stats = tk.Button(frame, text="Show Statistics", command=show_stats)
btn_stats.grid(row=0, column=1, padx=10)

btn_hist = tk.Button(frame, text="Histogram", command=show_histogram)
btn_hist.grid(row=1, column=0, padx=10, pady=10)

btn_bar = tk.Button(frame, text="Bar Chart", command=show_bar)
btn_bar.grid(row=1, column=1, padx=10, pady=10)

btn_scatter = tk.Button(frame, text="Scatter Plot", command=show_scatter)
btn_scatter.grid(row=1, column=2, padx=10, pady=10)

text = tk.Text(root, height=15, width=80)
text.pack(pady=10)

root.mainloop()