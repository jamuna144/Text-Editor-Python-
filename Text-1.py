

import tkinter as tk                                     # Python GUI library (used to make windows/apps)
from tkinter import filedialog, messagebox                # filedialog → used to open/save file dialog boxes
                                                          # messagebox → used to show popup messages like alerts or warnings
def new_file():
    text.delete(1.0, tk.END)                              # delete() → removes text
                                                          # 1.0 → start deleting from line 1, character 0
                                                          # tk.END → delete till the end

def open_file():                                          # Creates a function named open_file
    file_path = (filedialog.askopenfilename               # Opens file explorer so user can choose a file.
                 (defaultextension='.txt',                # Default file type is .txt
                  filetypes=[('Text Files', 'txt')]))     # Shows only text files ( notes.txt, hello.txt)
    if file_path:                                         # This checks: Did the user select a file?  ( If YES → continue, If NO → stop)
        with open(file_path, 'r') as file:                # Opens the selected file in read mode ( 'r' means read only)
            text.delete(1.0, tk.END)                      # Clears the text box (removes old text), 1.0 = start (line 1, character 0), tk.END = till end of text
            text.insert(1.0, file.read())                 # file.read() = gets all text from file
                                                          # insert() = puts it in the Tkinter text area
def save_file():
    file_path = filedialog.asksaveasfilename(
        defaultextension='.txt',
        filetypes=[('Text Files', '*.txt')]
    )
    if file_path:                                        # Checks user selected a location or not
        with open(file_path, 'w') as file:               # Opens file in write mode 'w' means write/overwrite
            file.write(text.get(1.0, tk.END))            # This takes ALL text from your Tkinter text box. 1.0 → start (line 1, character 0), tk.END → till the end of text
                                                         # file.write(...): This saves (writes) that text into a file.
        messagebox.showinfo('File Saved',           # This displays an information popup box, 'File Saved' =This is the title of the popup window
                            'File saved successfully')   # This is the message shown inside the popup

root =tk.Tk()                                            # Creates the main application window
root.title("Simple Text Editor")                         # Window name becomes “Simple Text Editor”
root.geometry("400x300")                                 # Window size = 400 width, 300 height

menu = tk.Menu(root)                                     # Adds menu bar at top of window
root.config(menu=menu)                                   # Creates “File” dropdown menu
file_menu = tk.Menu(menu)
menu.add_cascade(label="File", menu=file_menu)
file_menu.add_command(label="New", command=new_file)      # Adds buttons: New → clears text
file_menu.add_command(label="Open", command=open_file)    #             : Open → opens file
file_menu.add_command(label="Save", command=save_file)    #             : Save → saves file
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)

text = tk.Text(root, wrap=tk.WORD, font=("Arial", 12), fg="black", bg="white")        # fg → text color (black), bg → background color (white)
text.pack(expand=tk.YES, fill=tk.BOTH)

root.mainloop()                                           # Keeps window running (very important)