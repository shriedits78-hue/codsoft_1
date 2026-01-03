import tkinter as tk
from tkinter import messagebox
import json
import os

DATA_FILE = "tasks_gui.json"


def load_tasks():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    return []


def save_tasks():
    with open(DATA_FILE, "w") as file:
        json.dump(tasks, file, indent=4)


def add_task():
    task = entry.get().strip()
    if not task:
        messagebox.showwarning("Warning", "Task cannot be empty.")
        return

    tasks.append({"title": task, "completed": False})
    entry.delete(0, tk.END)
    save_tasks()
    refresh_list()


def mark_completed():
    try:
        index = listbox.curselection()[0]
        tasks[index]["completed"] = True
        save_tasks()
        refresh_list()
    except IndexError:
        messagebox.showwarning("Warning", "Select a task first.")


def delete_task():
    try:
        index = listbox.curselection()[0]
        tasks.pop(index)
        save_tasks()
        refresh_list()
    except IndexError:
        messagebox.showwarning("Warning", "Select a task first.")


def refresh_list():
    listbox.delete(0, tk.END)
    for task in tasks:
        status = "✔" if task["completed"] else "❌"
        listbox.insert(tk.END, f"{status} {task['title']}")


tasks = load_tasks()

root = tk.Tk()
root.title("To-Do List App - Shrihari")
root.geometry("400x400")

entry = tk.Entry(root, width=40)
entry.pack(pady=10)

tk.Button(root, text="Add Task", command=add_task).pack()
tk.Button(root, text="Mark Completed", command=mark_completed).pack()
tk.Button(root, text="Delete Task", command=delete_task).pack()

listbox = tk.Listbox(root, width=50)
listbox.pack(pady=10)

refresh_list()
root.mainloop()
