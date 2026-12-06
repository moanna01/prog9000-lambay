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
 
 
