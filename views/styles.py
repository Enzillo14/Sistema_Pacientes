import tkinter as tk
from tkinter import ttk

# Color palette
BG_DARK = "#0f172a"
BG_CARD = "#1e293b"
BG_INPUT = "#334155"
ACCENT = "#38bdf8"
ACCENT2 = "#0ea5e9"
SUCCESS = "#22c55e"
ERROR = "#ef4444"
WARNING = "#f59e0b"
TEXT_PRIMARY = "#f1f5f9"
TEXT_SECONDARY = "#94a3b8"
BORDER = "#475569"

FONT_TITLE = ("Segoe UI", 18, "bold")
FONT_SUBTITLE = ("Segoe UI", 12, "bold")
FONT_BODY = ("Segoe UI", 10)
FONT_LABEL = ("Segoe UI", 9)
FONT_SMALL = ("Segoe UI", 8)

def apply_theme(root):
    style = ttk.Style(root)
    style.theme_use("clam")

    style.configure("TFrame", background=BG_DARK)
    style.configure("Card.TFrame", background=BG_CARD)
    style.configure("TLabel", background=BG_DARK, foreground=TEXT_PRIMARY, font=FONT_BODY)
    style.configure("Card.TLabel", background=BG_CARD, foreground=TEXT_PRIMARY, font=FONT_BODY)
    style.configure("Title.TLabel", background=BG_DARK, foreground=ACCENT, font=FONT_TITLE)
    style.configure("Subtitle.TLabel", background=BG_CARD, foreground=TEXT_PRIMARY, font=FONT_SUBTITLE)
    style.configure("Muted.TLabel", background=BG_CARD, foreground=TEXT_SECONDARY, font=FONT_LABEL)
    style.configure("Error.TLabel", background=BG_CARD, foreground=ERROR, font=FONT_LABEL)
    style.configure("Success.TLabel", background=BG_CARD, foreground=SUCCESS, font=FONT_LABEL)

    style.configure("TEntry",
        fieldbackground=BG_INPUT, foreground=TEXT_PRIMARY,
        insertcolor=TEXT_PRIMARY, borderwidth=0, font=FONT_BODY
    )
    style.configure("TCombobox",
        fieldbackground=BG_INPUT, foreground=TEXT_PRIMARY,
        background=BG_INPUT, selectbackground=BG_INPUT,
        arrowcolor=ACCENT, font=FONT_BODY
    )
    style.map("TCombobox", fieldbackground=[("readonly", BG_INPUT)])

    style.configure("Accent.TButton",
        background=ACCENT2, foreground="#0f172a",
        font=("Segoe UI", 10, "bold"), borderwidth=0,
        focusthickness=0, relief="flat"
    )
    style.map("Accent.TButton",
        background=[("active", ACCENT), ("pressed", "#0284c7")]
    )
    style.configure("TButton",
        background=BG_INPUT, foreground=TEXT_PRIMARY,
        font=FONT_BODY, borderwidth=0, focusthickness=0
    )
    style.map("TButton",
        background=[("active", BORDER)]
    )

    style.configure("Treeview",
        background=BG_INPUT, foreground=TEXT_PRIMARY,
        fieldbackground=BG_INPUT, borderwidth=0,
        rowheight=28, font=FONT_BODY
    )
    style.configure("Treeview.Heading",
        background=BG_CARD, foreground=ACCENT,
        font=("Segoe UI", 9, "bold"), borderwidth=0
    )
    style.map("Treeview",
        background=[("selected", ACCENT2)],
        foreground=[("selected", "#0f172a")]
    )

    style.configure("TSeparator", background=BORDER)
    style.configure("TScrollbar",
        background=BG_INPUT, troughcolor=BG_DARK,
        arrowcolor=TEXT_SECONDARY, borderwidth=0
    )


def make_card(parent, **kwargs):
    frame = ttk.Frame(parent, style="Card.TFrame", padding=16, **kwargs)
    return frame


def make_entry(parent, **kwargs):
    e = ttk.Entry(parent, font=FONT_BODY, **kwargs)
    return e


def make_label_entry(parent, text, row, col=0, entry_width=25):
    ttk.Label(parent, text=text, style="Muted.TLabel").grid(
        row=row, column=col, sticky="w", pady=(4, 0)
    )
    e = ttk.Entry(parent, width=entry_width)
    e.grid(row=row, column=col+1, sticky="ew", padx=(8, 0), pady=(4, 0))
    return e


def make_table(parent, columns, show="headings"):
    frame = ttk.Frame(parent, style="Card.TFrame")
    tree = ttk.Treeview(frame, columns=columns, show=show, selectmode="browse")
    vsb = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=vsb.set)
    tree.pack(side="left", fill="both", expand=True)
    vsb.pack(side="right", fill="y")
    return frame, tree


def show_message(label_widget, text, kind="error"):
    color = ERROR if kind == "error" else SUCCESS if kind == "success" else WARNING
    label_widget.configure(text=text, foreground=color)
    label_widget.after(4000, lambda: label_widget.configure(text=""))
