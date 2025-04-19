import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import re

class GitHubToDiscordApp:
    def __init__(self, root):
        self.root = root
        self.root.title("GitHub → Discord Link")
        self.root.geometry("800x600")

        self.canvas = tk.Canvas(root, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", self.on_resize)

        style = ttk.Style()
        style.configure("Transparent.TButton",
                        font=("Segoe UI", 10, "bold"),
                        foreground="white",
                        background="#222",
                        borderwidth=0,
                        relief="flat")
        style.map("Transparent.TButton",
                  background=[("active", "#444")])

        self.frame = tk.Frame(self.canvas, highlightthickness=0, bd=0)
        self.canvas.create_window((0, 0), window=self.frame, anchor='center', tags="frame")

        self.mode = tk.StringVar(value="single")
        self.link_list = []

        tk.Label(self.frame, text="Modus:", fg="black").pack()
        tk.Radiobutton(self.frame, text="Einzellink", variable=self.mode, value="single",
                       command=self.update_mode, fg="black", selectcolor="#ccc").pack()
        tk.Radiobutton(self.frame, text="Liste", variable=self.mode, value="list",
                       command=self.update_mode, fg="black", selectcolor="#ccc").pack()

        tk.Label(self.frame, text="GitHub Issue-Link eingeben:", fg="black").pack(pady=(10, 0))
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

    def on_resize(self, event):
        self.canvas.delete("gradient")
        self.draw_gradient(self.canvas, "#8e44ad", "#3498db", event.width, event.height)
        self.canvas.coords("frame", event.width // 2, event.height // 2)

    def draw_gradient(self, canvas, color1, color2, width, height):
        steps = 100
        r1, g1, b1 = self.root.winfo_rgb(color1)
        r2, g2, b2 = self.root.winfo_rgb(color2)
        r_ratio = (r2 - r1) / steps
        g_ratio = (g2 - g1) / steps
        b_ratio = (b2 - b1) / steps

        for i in range(steps):
            nr = int(r1 + (r_ratio * i)) >> 8
            ng = int(g1 + (g_ratio * i)) >> 8
            nb = int(b1 + (b_ratio * i)) >> 8
            color = f"#{nr:02x}{ng:02x}{nb:02x}"
            y1 = int(i * height / steps)
            y2 = int((i + 1) * height / steps)
            canvas.create_rectangle(0, y1, width, y2, outline="", fill=color, tags="gradient")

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
