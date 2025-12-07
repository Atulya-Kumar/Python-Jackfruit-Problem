import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import csv
import os

FILE_NAME = "stud.csv"
HEADERS = ["STUDENT NAME", "STUDENT ID", "CHEMISTRY", "MATHS", "COMPUTER SCIENCE", "PHYSICS", "ENGLISH"]

def init_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(HEADERS)

def read_data():
    init_file()
    with open(FILE_NAME, "r") as f:
        reader = csv.reader(f)
        data = list(reader)
    if len(data) > 0:
        return data[1:]
    return []

def write_data(rows):
    with open(FILE_NAME, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(HEADERS)
        writer.writerows(rows)

def append_data(row):
    init_file()
    with open(FILE_NAME, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(row)

def delete_by_name(name_to_del):
    rows = read_data()
    new_rows = [row for row in rows if row[0] != name_to_del]
    write_data(new_rows)
    return len(rows) != len(new_rows)

def search_by_id(target_id):
    rows = read_data()
    results = [row for row in rows if row[1] == target_id]
    return results

def sort_data_by_subject(subject_name):
    rows = read_data()
    try:
        idx = HEADERS.index(subject_name)
        rows.sort(key=lambda x: int(x[idx]), reverse=True)
        return rows
    except ValueError:
        return rows

def app():
    root = tk.Tk()
    root.title("Student Record Management System")
    root.geometry("1000x600")
    
    style = ttk.Style()
    style.theme_use("clam")
    
    input_frame = tk.LabelFrame(root, text="Student Details", padx=10, pady=10)
    input_frame.pack(fill="x", padx=10, pady=5)

    entries = {}
    for i, header in enumerate(HEADERS):
        lbl = tk.Label(input_frame, text=header)
        lbl.grid(row=0, column=i, padx=5, pady=5)
        ent = tk.Entry(input_frame, width=12)
        ent.grid(row=1, column=i, padx=5, pady=5)
        entries[header] = ent

    tree_frame = tk.Frame(root)
    tree_frame.pack(fill="both", expand=True, padx=10, pady=5)

    columns = HEADERS
    tree = ttk.Treeview(tree_frame, columns=columns, show="headings", selectmode="browse")
    
    scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=tree.yview)
    tree.configure(yscroll=scrollbar.set)
    scrollbar.pack(side="right", fill="y")
    tree.pack(side="left", fill="both", expand=True)

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=100, anchor="center")

    def refresh_table(data=None):
        for item in tree.get_children():
            tree.delete(item)
        if data is None:
            data = read_data()
        for row in data:
            tree.insert("", "end", values=row)

    def add_record():
        row = []
        try:
            for h in HEADERS:
                val = entries[h].get()
                if not val:
                    raise ValueError("Empty Field")
                row.append(val)
            
            append_data(row)
            refresh_table()
            for h in HEADERS:
                entries[h].delete(0, tk.END)
            messagebox.showinfo("Success", "Record Added")
        except ValueError:
            messagebox.showerror("Error", "Please fill all fields")

    def delete_record():
        selected = tree.selection()
        if selected:
            val = tree.item(selected)['values']
            name = str(val[0])
            if delete_by_name(name):
                refresh_table()
                messagebox.showinfo("Deleted", f"Deleted records for {name}")
        else:
            name_input = entries["STUDENT NAME"].get()
            if name_input:
                if delete_by_name(name_input):
                    refresh_table()
                    messagebox.showinfo("Deleted", f"Deleted records for {name_input}")
                else:
                    messagebox.showwarning("Not Found", "Name not found")
            else:
                messagebox.showwarning("Selection Error", "Select a row or enter a Name to delete")

    def search_record():
        target_id = simpledialog.askstring("Search Student", "Enter Student ID:")
        if target_id:
            results = search_by_id(target_id)
            if results:
                refresh_table(results)
            else:
                messagebox.showinfo("Not Found", "No student found with that ID")
                refresh_table()

    def sort_record():
        subject = sort_combo.get()
        if subject in HEADERS[2:]: 
            sorted_rows = sort_data_by_subject(subject)
            refresh_table(sorted_rows)
        else:
            messagebox.showwarning("Error", "Select a valid subject to sort")

    btn_frame = tk.Frame(root, pady=10)
    btn_frame.pack(fill="x")

    tk.Button(btn_frame, text="Add Record", command=add_record, bg="#d1e7dd", width=15).pack(side="left", padx=10)
    tk.Button(btn_frame, text="Delete (Name/Select)", command=delete_record, bg="#f8d7da", width=20).pack(side="left", padx=10)
    tk.Button(btn_frame, text="Search (Prompt ID)", command=search_record, bg="#fff3cd", width=18).pack(side="left", padx=10)
    tk.Button(btn_frame, text="Reset View", command=lambda: refresh_table(), width=15).pack(side="left", padx=10)

    sort_frame = tk.Frame(btn_frame)
    sort_frame.pack(side="right", padx=10)
    tk.Label(sort_frame, text="Sort by:").pack(side="left")
    sort_combo = ttk.Combobox(sort_frame, values=HEADERS[2:], state="readonly", width=15)
    sort_combo.pack(side="left", padx=5)
    tk.Button(sort_frame, text="Go", command=sort_record).pack(side="left")

    init_file()
    refresh_table()
    root.mainloop()

if __name__ == "__main__":
    app()
