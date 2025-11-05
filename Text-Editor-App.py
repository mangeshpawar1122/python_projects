# Text Editor App
import tkinter as tk
from tkinter import filedialog, messagebox

def open_file():
    file_path = filedialog.askopenfilename()
    if file_path:
        with open(file_path, 'r') as file:
            text_area.delete(1.0, tk.END)
            text_area.insert(tk.END, file.read())
        root.title(f"Text Editor - {file_path}")

def save_file():
    file_path = filedialog.asksaveasfilename(defaultextension=".txt",
                                             filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])
    if file_path:
        with open(file_path, 'w') as file:
            file.write(text_area.get(1.0, tk.END))
        root.title(f"Text Editor - {file_path}")

def close_file():
    text_area.delete(1.0, tk.END)
    root.title("Text Editor App")

def about():
    messagebox.showinfo("About", "Simple Text Editor App\nCreated with Tkinter in Python")
root = tk.Tk()
root.title("Text Editor App")
text_area = tk.Text(root, wrap='word', font=('normal', 15))
text_area.pack(expand=1, fill='both')
menu_bar = tk.Menu(root)
file_menu = tk.Menu(menu_bar, tearoff=0)    
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_command(label="Close", command=close_file)
file_menu.add_command(label="Save As", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)
menu_bar.add_cascade(label="File", menu=file_menu)
root.config(menu=menu_bar)
help_menu = tk.Menu(menu_bar, tearoff=0)
help_menu.add_command(label="About", command=about)
menu_bar.add_cascade(label="Help", menu=help_menu)
root.config(menu=menu_bar)
root.mainloop()
