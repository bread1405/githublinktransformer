import tkinter as tk
from tkinter import messagebox
from tkinter import PhotoImage
from tkinter import ttk
import re

class GitHubToDiscordApp:
    def __init__(self, root):
        self.root = root
        self.root.title("GitHub → Discord Link")
        self.root.geometry("800x600")

        self.bg_image = PhotoImage(file="verstappen-psychose.png")
        self.canvas = tk.Canvas(root, width=800, height=600, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.create_image(400, 300, image=self.bg_image)  # zentriert

        style = ttk.Style()
        style.configure("Transparent.TButton",
                        font=("Segoe UI", 10, "bold"),
                        foreground="white",
                        background="#222",
                        borderwidth=0,
                        relief="flat")
        style.map("Transparent.TButton",
                  background=[("active", "#444")])

        self.frame = tk.Frame(self.canvas)
        self.frame.place(relx=0.5, rely=0.5, anchor='center')

        self.mode = tk.StringVar(value="single")
        self.link_list = []

        tk.Label(self.frame, text="Modus:", fg="white", bg="#222").pack()
        tk.Radiobutton(self.frame, text="Einzellink", variable=self.mode, value="single",
                       command=self.update_mode, bg="#222", fg="white", selectcolor="#444").pack()
        tk.Radiobutton(self.frame, text="Liste", variable=self.mode, value="list",
                       command=self.update_mode, bg="#222", fg="white", selectcolor="#444").pack()

        tk.Label(self.frame, text="GitHub Issue-Link eingeben:", fg="white", bg="#222").pack(pady=(10, 0))
        self.entry = tk.Entry(self.frame, width=60)
        self.entry.pack(pady=5)

        self.action_button = ttk.Button(self.frame, text="Generieren", command=self.handle_action, style="Transparent.TButton")
        self.action_button.pack(pady=5)

        self.copy_all_button = ttk.Button(self.frame, text="Alle kopieren", command=self.copy_all, style="Transparent.TButton")
        self.copy_all_button.pack(pady=5)
        self.copy_all_button.state(["disabled"])

        self.output_var = tk.StringVar()
        self.output_entry = tk.Entry(self.frame, textvariable=self.output_var, width=80, state="readonly")
        self.output_entry.pack(pady=10)

   

    def update_mode(self):
        self.link_list.clear()
        self.output_var.set("")
        self.copy_all_button.state(["disabled"])
        if self.mode.get() == "single":
            self.action_button.config(text="Generieren")
        else:
            self.action_button.config(text="Zur Liste hinzufügen")

    def handle_action(self):
        url = self.entry.get().strip()
        match = re.search(r'/issues/(\d+)', url)
        if not match:
            messagebox.showerror("Fehler", "Kein gültiger GitHub-Issue-Link.")
            return

        issue_number = match.group(1)
        formatted = f"[#{issue_number}]({url})"

        if self.mode.get() == "single":
            self.output_var.set(formatted)
            self.root.clipboard_clear()
            self.root.clipboard_append(formatted)
            messagebox.showinfo("Kopiert!", "Hyperlink wurde in die Zwischenablage kopiert.")
        else:
            self.link_list.append(formatted)
            joined = ", ".join(self.link_list)
            self.output_var.set(joined)
            self.copy_all_button.state(["!disabled"])
            self.entry.delete(0, tk.END)

    def copy_all(self):
        text = self.output_var.get()
        self.root.clipboard_clear()
        self.root.clipboard_append(text)
        messagebox.showinfo("Kopiert!", "Alle Links wurden in die Zwischenablage kopiert.")

root = tk.Tk()
app = GitHubToDiscordApp(root)
root.mainloop()
