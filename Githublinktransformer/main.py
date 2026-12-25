import re
import tkinter as tk


class GitHubToDiscordApp:
    BG_APP = "#0f1115"
    BG_CARD = "#161920"
    BG_INPUT = "#101318"
    BORDER = "#262c36"
    BORDER_FOCUS = "#5b8def"
    TEXT_PRIMARY = "#e6eaf2"
    TEXT_SELECTED = "#0f1115"
    TEXT_MUTED = "#8d96a5"
    SELECTED_BG = "#e6eaf2"
    ACCENT = "#2f6fed"
    ACCENT_HOVER = "#3d7cf5"
    BTN_SECONDARY = "#202530"
    BTN_SECONDARY_HOVER = "#2a3140"
    BTN_DISABLED_BG = "#1a1e26"
    BTN_DISABLED_FG = "#5c6473"
    SUCCESS = "#3fb950"
    ERROR = "#f85149"

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("GitHub -> Discord Link")
        self.root.geometry("680x450")
        self.root.minsize(540, 400)
        self.root.configure(bg=self.BG_APP)

        self.mode = tk.StringVar(value="single")
        self.link_list: list[str] = []
        self.output_var = tk.StringVar()
        self.status_var = tk.StringVar(value="")

        self._build_ui()
        self._update_mode_buttons()

    def _build_ui(self):
        outer = tk.Frame(self.root, bg=self.BG_APP)
        outer.pack(fill="both", expand=True, padx=28, pady=28)

        card_border = tk.Frame(outer, bg=self.BORDER, padx=1, pady=1)
        card_border.place(relx=0.5, rely=0.5, anchor="center", relwidth=1.0)

        card = tk.Frame(card_border, bg=self.BG_CARD, padx=28, pady=28)
        card.pack(fill="both", expand=True)

        header = tk.Frame(card, bg=self.BG_CARD)
        header.pack(fill="x", pady=(0, 22))

        title_box = tk.Frame(header, bg=self.BG_CARD)
        title_box.pack(side="left")

        tk.Label(
            title_box,
            text="GitHub -> Discord Link",
            bg=self.BG_CARD,
            fg=self.TEXT_PRIMARY,
            font=("Segoe UI", 16, "bold"),
        ).pack(anchor="w")

        tk.Label(
            title_box,
            text="Issue-Link zu Discord Markdown",
            bg=self.BG_CARD,
            fg=self.TEXT_MUTED,
            font=("Segoe UI", 10),
        ).pack(anchor="w", pady=(2, 0))

        mode_box = tk.Frame(
            header,
            bg=self.BG_INPUT,
            highlightbackground=self.BORDER,
            highlightthickness=1,
        )
        mode_box.pack(side="right", anchor="n")

        self.single_radio = tk.Radiobutton(
            mode_box,
            text="Einzellink",
            variable=self.mode,
            value="single",
            indicatoron=0,
            command=self.update_mode,
            selectcolor=self.SELECTED_BG,
            activebackground=self.SELECTED_BG,
            activeforeground=self.TEXT_SELECTED,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            bd=0,
            padx=14,
            pady=7,
            cursor="hand2",
        )
        self.single_radio.pack(side="left")

        self.list_radio = tk.Radiobutton(
            mode_box,
            text="Liste",
            variable=self.mode,
            value="list",
            indicatoron=0,
            command=self.update_mode,
            selectcolor=self.SELECTED_BG,
            activebackground=self.SELECTED_BG,
            activeforeground=self.TEXT_SELECTED,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            bd=0,
            padx=14,
            pady=7,
            cursor="hand2",
        )
        self.list_radio.pack(side="left")

        tk.Label(
            card,
            text="GITHUB ISSUE-LINK",
            bg=self.BG_CARD,
            fg=self.TEXT_MUTED,
            font=("Segoe UI", 9, "bold"),
        ).pack(anchor="w", pady=(0, 6))

        entry_wrap = tk.Frame(card, bg=self.BORDER, padx=1, pady=1)
        entry_wrap.pack(fill="x")

        self.entry = tk.Entry(
            entry_wrap,
            bg=self.BG_INPUT,
            fg=self.TEXT_PRIMARY,
            insertbackground=self.TEXT_PRIMARY,
            relief="flat",
            font=("Consolas", 10),
            bd=0,
        )
        self.entry.pack(fill="x", ipady=10, padx=12)
        self.entry.bind("<FocusIn>", lambda _e: entry_wrap.configure(bg=self.BORDER_FOCUS))
        self.entry.bind("<FocusOut>", lambda _e: entry_wrap.configure(bg=self.BORDER))
        self.entry.bind("<Return>", lambda _e: self.handle_action())

        tk.Label(
            card,
            text="AKTIONEN",
            bg=self.BG_CARD,
            fg=self.TEXT_MUTED,
            font=("Segoe UI", 9, "bold"),
        ).pack(anchor="w", pady=(16, 6))

        actions = tk.Frame(card, bg=self.BG_CARD)
        actions.pack(fill="x", pady=(0, 20))

        self.action_button = tk.Button(
            actions,
            text="Generieren & kopieren",
            command=self.handle_action,
            bg=self.ACCENT,
            fg="#ffffff",
            activebackground=self.ACCENT_HOVER,
            activeforeground="#ffffff",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            bd=0,
            padx=16,
            pady=9,
            cursor="hand2",
        )
        self.action_button.pack(side="left")

        self.copy_all_button = tk.Button(
            actions,
            text="Alle kopieren",
            command=self.copy_all,
            bg=self.BTN_DISABLED_BG,
            fg=self.BTN_DISABLED_FG,
            disabledforeground=self.BTN_DISABLED_FG,
            activebackground=self.BTN_SECONDARY_HOVER,
            activeforeground=self.TEXT_PRIMARY,
            font=("Segoe UI", 10),
            relief="flat",
            bd=0,
            padx=16,
            pady=9,
            state="disabled",
            cursor="arrow",
        )
        self.copy_all_button.pack(side="left", padx=(8, 0))

        self.clear_button = tk.Button(
            actions,
            text="Leeren",
            command=self.clear_all,
            bg=self.BTN_SECONDARY,
            fg=self.TEXT_PRIMARY,
            activebackground=self.BTN_SECONDARY_HOVER,
            activeforeground=self.TEXT_PRIMARY,
            font=("Segoe UI", 10),
            relief="flat",
            bd=0,
            padx=16,
            pady=9,
            cursor="hand2",
        )
        self.clear_button.pack(side="right")

        tk.Label(
            card,
            text="AUSGABE",
            bg=self.BG_CARD,
            fg=self.TEXT_MUTED,
            font=("Segoe UI", 9, "bold"),
        ).pack(anchor="w", pady=(0, 6))

        out_wrap = tk.Frame(card, bg=self.BORDER, padx=1, pady=1)
        out_wrap.pack(fill="x")

        self.output_entry = tk.Entry(
            out_wrap,
            textvariable=self.output_var,
            bg=self.BG_INPUT,
            fg="#b8c4d9",
            readonlybackground=self.BG_INPUT,
            relief="flat",
            font=("Consolas", 10),
            bd=0,
            state="readonly",
        )
        self.output_entry.pack(fill="x", ipady=10, padx=12)

        self.status_label = tk.Label(
            card,
            textvariable=self.status_var,
            bg=self.BG_CARD,
            fg=self.TEXT_MUTED,
            font=("Segoe UI", 9),
        )
        self.status_label.pack(anchor="w", pady=(14, 0))

    def _set_copy_all_enabled(self, enabled: bool):
        if enabled:
            self.copy_all_button.configure(
                state="normal",
                bg=self.BTN_SECONDARY,
                fg=self.TEXT_PRIMARY,
                cursor="hand2",
            )
        else:
            self.copy_all_button.configure(
                state="disabled",
                bg=self.BTN_DISABLED_BG,
                fg=self.BTN_DISABLED_FG,
                cursor="arrow",
            )

    def _update_mode_buttons(self):
        is_single = self.mode.get() == "single"
        self.single_radio.configure(
            bg=self.SELECTED_BG if is_single else self.BG_INPUT,
            fg=self.TEXT_SELECTED if is_single else self.TEXT_MUTED,
        )
        self.list_radio.configure(
            bg=self.BG_INPUT if is_single else self.SELECTED_BG,
            fg=self.TEXT_MUTED if is_single else self.TEXT_SELECTED,
        )

    def _set_status(self, message: str, color: str | None = None):
        self.status_var.set(message)
        self.status_label.configure(fg=color or self.TEXT_MUTED)

    def _copy_to_clipboard(self, text: str):
        self.root.clipboard_clear()
        self.root.clipboard_append(text)

    def update_mode(self):
        self.link_list.clear()
        self.output_var.set("")
        self._set_copy_all_enabled(False)
        self._update_mode_buttons()
        if self.mode.get() == "single":
            self.action_button.configure(text="Generieren & kopieren")
            self._set_status("Modus: Einzellink")
        else:
            self.action_button.configure(text="Zur Liste hinzufügen")
            self._set_status("Modus: Liste (mit Komma getrennt)")

    def clear_all(self):
        self.link_list.clear()
        self.entry.delete(0, tk.END)
        self.output_var.set("")
        self._set_copy_all_enabled(False)
        self._set_status("Zurückgesetzt.")

    def handle_action(self):
        url = self.entry.get().strip()
        match = re.search(r"/issues/(\d+)", url)
        if not match:
            self._set_status("Kein gültiger GitHub-Issue-Link (erwartet: .../issues/<Nr>).", self.ERROR)
            return

        issue_number = match.group(1)
        formatted = f"[#{issue_number}]({url})"

        if self.mode.get() == "single":
            self.output_var.set(formatted)
            self._copy_to_clipboard(formatted)
            self._set_status(f"Kopiert: {formatted}", self.SUCCESS)
        else:
            self.link_list.append(formatted)
            joined = ", ".join(self.link_list)
            self.output_var.set(joined)
            self._set_copy_all_enabled(True)
            self.entry.delete(0, tk.END)
            self._set_status(f"Hinzugefügt ({len(self.link_list)} Links in der Liste).", self.SUCCESS)

    def copy_all(self):
        text = self.output_var.get()
        if not text:
            return
        self._copy_to_clipboard(text)
        self._set_status(f"{len(self.link_list)} Links in die Zwischenablage kopiert.", self.SUCCESS)


if __name__ == "__main__":
    root = tk.Tk()
    app = GitHubToDiscordApp(root)
    root.mainloop()
