import tkinter as tk
from tkinter import filedialog, messagebox, font
import os

class ModernNotepad:
    def __init__(self, root):
        self.root = root
        self.root.title("Notepad - Untitled")
        self.root.geometry("800x600")
        self.root.minsize(400, 300)        
#path value
        self.current_file = None
#font ui 
        self.font_family = "Tahoma"
        self.font_size = 12
        self.text_font = font.Font(family=self.font_family, size=self.font_size)
        self.create_widgets()
        self.create_menu()
        self.setup_status_bar()

    def create_widgets(self):
        main_frame = tk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True)
#Text
        self.text_area = tk.Text(
            main_frame, 
            wrap=tk.WORD,
            font=self.text_font,
            undo=True,
            bg="#ffffff",
            fg="#333333",
            selectbackground="#a8d0e6",
            selectforeground="#000000"
        )
#scrolbar
        self.scrollbar = tk.Scrollbar(main_frame, orient=tk.VERTICAL, command=self.text_area.yview)
        self.text_area.configure(yscrollcommand=self.scrollbar.set)
        self.text_area.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def create_menu(self):
        menubar = tk.Menu(self.root, font=("Segoe UI", 9))
        self.root.config(menu=menubar)
#File menu
        file_menu = tk.Menu(menubar, tearoff=0, font=("Segoe UI", 9))
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="New", accelerator="Ctrl+N", command=self.new_file)
        file_menu.add_command(label="Open...", accelerator="Ctrl+O", command=self.open_file)
        file_menu.add_command(label="Save", accelerator="Ctrl+S", command=self.save_file)
        file_menu.add_command(label="Save As...", accelerator="Ctrl+Shift+S", command=self.save_as_file)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", accelerator="Alt+F4", command=self.quit_app)
#Edit menu
        edit_menu = tk.Menu(menubar, tearoff=0, font=("Segoe UI", 9))
        menubar.add_cascade(label="Edit", menu=edit_menu)
        edit_menu.add_command(label="Cut", accelerator="Ctrl+X", command=self.cut)
        edit_menu.add_command(label="Copy", accelerator="Ctrl+C", command=self.copy)
        edit_menu.add_command(label="Paste", accelerator="Ctrl+V", command=self.paste)
        edit_menu.add_separator()
        edit_menu.add_command(label="Select All", accelerator="Ctrl+A", command=self.select_all)
        edit_menu.add_command(label="Time/Date", accelerator="F5", command=self.insert_time)
#Help menu
        help_menu = tk.Menu(menubar, tearoff=0, font=("Segoe UI", 9))
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About Notepad", command=self.show_about)
#keyshortcut
        self.root.bind('<Control-n>', lambda e: self.new_file())
        self.root.bind('<Control-o>', lambda e: self.open_file())
        self.root.bind('<Control-s>', lambda e: self.save_file())
        self.root.bind('<Control-Shift-S>', lambda e: self.save_as_file())
        self.root.bind('<Control-x>', lambda e: self.cut())
        self.root.bind('<Control-c>', lambda e: self.copy())
        self.root.bind('<Control-v>', lambda e: self.paste())
        self.root.bind('<Control-a>', lambda e: self.select_all())
        self.root.bind('<F5>', lambda e: self.insert_time())

    def setup_status_bar(self):
        self.status_bar = tk.Label(
            self.root, 
            text="Ln 1, Col 1 | UTF-8", 
            bd=1, 
            relief=tk.SUNKEN, 
            anchor=tk.W,
            font=("Segoe UI", 8)
        )
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
#refreshrat
        self.text_area.bind('<KeyRelease>', self.update_status_bar)
        self.text_area.bind('<ButtonRelease-1>', self.update_status_bar)

    def update_status_bar(self, event=None):
        try:
            cursor_pos = self.text_area.index(tk.INSERT)
            line, col = cursor_pos.split('.')
            self.status_bar.config(text=f"Ln {line}, Col {col} | UTF-8")
        except:
            pass
#file
    def new_file(self):
        if self.check_changes():
            self.text_area.delete(1.0, tk.END)
            self.current_file = None
            self.root.title("Notepad - Untitled")
            self.update_status_bar()

    def open_file(self):
        if self.check_changes():
            file_path = filedialog.askopenfilename(
                defaultextension=".txt",
                filetypes=[("Text Documents", "*.txt"), ("All Files", "*.*")]
            )
            if file_path:
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                    self.text_area.delete(1.0, tk.END)
                    self.text_area.insert(1.0, content)
                    self.current_file = file_path
                    self.root.title(f"Notepad - {os.path.basename(file_path)}")
                    self.update_status_bar()
                except Exception as e:
                    messagebox.showerror("Error", f"Could not open file:\n{e}")

    def save_file(self):
        if self.current_file:
            self._write_to_file()
        else:
            self.save_as_file()

    def save_as_file(self):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Documents", "*.txt"), ("All Files", "*.*")],
            initialfile="Untitled.txt"
        )
        if file_path:
            self.current_file = file_path
            self._write_to_file()
            self.root.title(f"Notepad - {os.path.basename(file_path)}")

    def _write_to_file(self):
        try:
            content = self.text_area.get(1.0, tk.END)
            with open(self.current_file, 'w', encoding='utf-8') as f:
                f.write(content)
#massage status bar
        except Exception as e:
            messagebox.showerror("Error", f"Could not save file:\n{e}")

    def check_changes(self):
        return True

    def quit_app(self):
        if self.check_changes():
            self.root.destroy()

#Edit
    def cut(self):
        self.text_area.event_generate("<<Cut>>")
        
    def copy(self):
        self.text_area.event_generate("<<Copy>>")
        
    def paste(self):
        self.text_area.event_generate("<<Paste>>")
        
    def select_all(self):
        self.text_area.tag_add(tk.SEL, "1.0", tk.END)
        self.text_area.mark_set(tk.INSERT, "1.0")
        self.text_area.see(tk.INSERT)
        return 'break'

    def insert_time(self):
        import datetime
        current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.text_area.insert(tk.INSERT, current_time)

    def show_about(self):
        messagebox.showinfo("About Notepad",  "A modern text editor.\n""UTF-8")

if __name__ == "__main__":
    root = tk.Tk()
    try:
        root.tk.call('tk', 'scaling', 1.0) 
    except:
        pass
    app = ModernNotepad(root)
    root.mainloop()
