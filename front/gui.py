import tkinter as tk
from tkinter import filedialog
from src.csv_processor import process_csv
from src.pdf_generator import generate_pdf_type1, generate_pdf_type2

def open_file():
    file_path = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
    if file_path:
        data = process_csv(file_path)
        return data

def create_pdf_type1():
    data = open_file()
    if data:
        generate_pdf_type1(data)

def create_pdf_type2():
    data = open_file()
    if data:
        generate_pdf_type2(data)

def run_app():
    root = tk.Tk()
    root.title("CSV to PDF Converter")

    btn_open_file = tk.Button(root, text="Generate PDF Type 1", command=create_pdf_type1)
    btn_open_file.pack(pady=10)

    btn_open_file = tk.Button(root, text="Generate PDF Type 2", command=create_pdf_type2)
    btn_open_file.pack(pady=10)

    root.mainloop()