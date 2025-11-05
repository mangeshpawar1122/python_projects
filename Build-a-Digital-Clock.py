# # Digital Clock using Tkinter in Python
# # This code creates a simple digital clock that updates every second.
# TIME MODULE: time
# TKINTER MODULE: tkinter
# CURRENT TIME: time.strftime("%H:%M:%S")
#DATE AND TIME UPDATE: label.after(1000, update_clock)

import tkinter as tk
from time import strftime

def update_clock():
    current_time = strftime("%H:%M:%S %p \n %D")
    label.config(text=current_time)
    label.after(1000, update_clock)

root = tk.Tk()
root.title("Digital Clock")

label = tk.Label(root, font=('normal', 70), bg='black', fg='white')
label.pack(padx=20, pady=20)

update_clock()
root.mainloop()