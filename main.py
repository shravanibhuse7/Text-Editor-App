# import tkinter for creating the GUI apps
import tkinter as tk
from tkinter import messagebox, filedialog

#main window code
root = tk.Tk()
root.title("Text Editor")
root.geometry("800x600")

#create text editor area
text=tk.Text(
    root,                   #parent window
    wrap=tk.WORD,           #wrap text by words
    font=("Arial", 12)      #font style and size
)
text.pack(expand=True, fill=tk.BOTH)  #expand to fill the window

#main logic starts now
#function1 to create new file
def new_file():
    text.delete(1.0, tk.END)  #clear the text area

#function2 to open existing file
def open_file():
    file_path= filedialog.askopenfilename(
        defaultextension=".txt",
        filetypes=[("Text files", "*.txt")]
    )
    if file_path:
        with open(file_path, "r") as file:
            text.delete(1.0, tk.END)
            text.insert(tk.END, file.read())

#funtion3 to save the file
def save_file():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text files", "*.txt")]
    )
    if file_path:
        with open(file_path, "w") as file:
            file.write(text.get(1.0, tk.END))

    messagebox.showinfo("Info", "File saved successfully!")

#create menu bar
menu = tk.Menu(root)
root.config(menu=menu)
file_menu = tk.Menu(menu)

#new,save,open,exit options
menu.add_cascade(label="File", menu=file_menu)
file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)

#run the main loop
root.mainloop()