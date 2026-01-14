# app_gui.py
import warnings
warnings.filterwarnings("ignore")

import tkinter as tk
from tkinter import ttk, messagebox
from summarizer_tfidf import tfidf_summarizer as extractive_summarizer
from summarizer_abstractive import abstractive_summarizer

# Main window
root = tk.Tk()
root.title("🧠 Text Summarizer")
root.geometry("800x600")
root.config(bg="#f4f4f4")

# Title
title_label = tk.Label(root, text="🧠 Text Summarizer", font=("Arial", 20, "bold"), bg="#f4f4f4")
title_label.pack(pady=10)

# Mode selection
mode_var = tk.StringVar(value="extractive")
mode_frame = tk.Frame(root, bg="#f4f4f4")
mode_frame.pack()
tk.Label(mode_frame, text="Select Summarizer Type:", bg="#f4f4f4", font=("Arial", 12)).grid(row=0, column=0, padx=5)
tk.Radiobutton(mode_frame, text="Extractive (TF-IDF)", variable=mode_var, value="extractive", bg="#f4f4f4").grid(row=0, column=1)
tk.Radiobutton(mode_frame, text="Abstractive (T5 Model)", variable=mode_var, value="abstractive", bg="#f4f4f4").grid(row=0, column=2)

# Input text
tk.Label(root, text="Enter text to summarize:", bg="#f4f4f4", font=("Arial", 12)).pack(pady=5)
input_text = tk.Text(root, wrap="word", height=10, width=80, font=("Arial", 11))
input_text.pack(pady=5)

# Frame for settings
settings_frame = tk.Frame(root, bg="#f4f4f4")
settings_frame.pack(pady=5)

# Extractive option: number of sentences
sent_label = tk.Label(settings_frame, text="Number of summary sentences:", bg="#f4f4f4", font=("Arial", 12))
sent_entry = tk.Entry(settings_frame, width=5)
sent_entry.insert(0, "3")

# Abstractive option: length dropdown
length_label = tk.Label(settings_frame, text="Summary length:", bg="#f4f4f4", font=("Arial", 12))
length_option = ttk.Combobox(settings_frame, values=["short", "medium", "long"], width=10, state="readonly")
length_option.set("medium")

# Function to toggle UI
def update_options():
    if mode_var.get() == "extractive":
        length_label.grid_forget()
        length_option.grid_forget()
        sent_label.grid(row=0, column=0, padx=5)
        sent_entry.grid(row=0, column=1)
    else:
        sent_label.grid_forget()
        sent_entry.grid_forget()
        length_label.grid(row=0, column=0, padx=5)
        length_option.grid(row=0, column=1)

mode_var.trace("w", lambda *args: update_options())
update_options()

# Output box
tk.Label(root, text="Summarized Text:", bg="#f4f4f4", font=("Arial", 12)).pack(pady=5)
output_text = tk.Text(root, wrap="word", height=10, width=80, font=("Arial", 11))
output_text.pack(pady=5)

# Summarize button
def summarize():
    text = input_text.get("1.0", tk.END).strip()
    if not text:
        messagebox.showwarning("Input Error", "Please enter text to summarize.")
        return

    if mode_var.get() == "extractive":
        try:
            num_sent = int(sent_entry.get())
            summary = extractive_summarizer(text, num_sent)
        except ValueError:
            messagebox.showerror("Input Error", "Enter a valid number of sentences.")
            return
    else:
        length_choice = length_option.get()
        summary = abstractive_summarizer(text, length_choice)

    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, summary)

summarize_btn = tk.Button(root, text="Summarize Text", command=summarize, font=("Arial", 12, "bold"), bg="#4CAF50", fg="white")
summarize_btn.pack(pady=10)

root.mainloop()
