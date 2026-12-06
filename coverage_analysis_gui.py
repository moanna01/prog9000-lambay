# Name: Lambay Island Coverage Analysis
# File: coverage_analysis_gui.py
# Author: Moanna Mokarram Urmi
# Student No: A00083296
# Module: PROG 9000 Introduction to Programming

"""
Graphical user interface for the Lambay Island
coverage analysis.
"""



import os
from tkinter import *
from tkinter import filedialog, messagebox
 
from coverage_analysis import Analysis
 
# The DTM is in the 'data' folder next to this file
DTM_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "lambay_island_dtm.tif")
 
 
def browse_folder():
    folder = filedialog.askdirectory()
    folder_entry.delete(0, END)
    folder_entry.insert(0, folder)
 
def run_analysis():
    if folder_entry.get() == "":
        messagebox.showwarning("Missing folder", "Please choose an output folder.")
        return

    analysis = Analysis(url_entry.get(), folder_entry.get(), DTM_PATH)
    try:
        for name, step in analysis.steps():
            step()
        messagebox.showinfo("Finished", "Analysis complete!")
    except Exception as error:
        messagebox.showerror("Error", f"{name} failed:\n{error}")


window = Tk()
window.title("Lambay Island Coverage Analysis")


# 1a - dataset URL
Label(window, text="Dataset URL:").grid(row=0, column=0)
url_entry = Entry(window, width=80)
url_entry.insert(0, "https://storage.googleapis.com/surveying/modules/prog9000/lambay_island_dataset.csv")
url_entry.grid(row=0, column=1)

# 1b - output folder
Label(window, text="Output folder:").grid(row=1, column=0)
folder_entry = Entry(window, width=80)
folder_entry.grid(row=1, column=1)
Button(window, text="Browse", command=browse_folder).grid(row=1, column=2)

# 1c - run button
Button(window, text="Run", command=run_analysis).grid(row=2, column=1)

window.mainloop()

