import random
import tkinter as tk
from tkinter import ttk

from algorithms import ALGORITHMS

BG = "#0d1117"
PANEL = "#161b22"
TEXT = "#e6edf3"
BAR = "#58a6ff"
COMPARE = "#f2cc60"
SWAP = "#f85149"
SORTED = "#3fb950"


class App:
    def __init__(self, root):
        self.root = root
        self.ready = False
        self.data = []
        self.colors = {}
        root.title("Sorting Algorithm Visualizer")
        root.geometry("1000x620")
        root.minsize(700, 450)
        root.configure(bg=BG)
        self.build_styles()
        self.build_controls()
        self.build_canvas()
        self.ready = True
        self.generate()

    def build_styles(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TFrame", background=PANEL)
        style.configure("TLabel", background=PANEL, foreground=TEXT)
        style.configure("TButton", background="#238636", foreground="white", borderwidth=0, padding=6)
        style.map("TButton", background=[("active", "#2ea043")])
        style.configure("TCombobox", fieldbackground=BG, background=PANEL, foreground=TEXT, arrowcolor=TEXT, bordercolor=PANEL)
        style.map("TCombobox", fieldbackground=[("readonly", BG)], foreground=[("readonly", TEXT)])
        style.configure("Horizontal.TScale", background=PANEL, troughcolor=BG)
        self.root.option_add("*TCombobox*Listbox.background", BG)
        self.root.option_add("*TCombobox*Listbox.foreground", TEXT)

    def build_controls(self):
        bar = ttk.Frame(self.root, padding=10)
        bar.pack(side="top", fill="x")

        ttk.Label(bar, text="Algorithm").pack(side="left", padx=(0, 6))
        self.algo = ttk.Combobox(bar, values=list(ALGORITHMS), state="readonly", width=16)
        self.algo.current(0)
        self.algo.pack(side="left", padx=(0, 20))

        ttk.Label(bar, text="Size").pack(side="left", padx=(0, 6))
        self.size = tk.DoubleVar(value=60)
        ttk.Scale(bar, from_=10, to=200, variable=self.size, orient="horizontal",
                  length=180, command=self.on_size_change).pack(side="left")
        self.size_label = ttk.Label(bar, text="60", width=4)
        self.size_label.pack(side="left", padx=(6, 20))

        ttk.Button(bar, text="Generate", command=self.generate).pack(side="left")

    def build_canvas(self):
        self.canvas = tk.Canvas(self.root, bg=BG, highlightthickness=0)
        self.canvas.pack(side="top", fill="both", expand=True)
        self.canvas.bind("<Configure>", lambda event: self.draw())

    def on_size_change(self, value):
        self.size_label.config(text=str(int(float(value))))
        if self.ready:
            self.generate()

    def generate(self):
        n = int(self.size.get())
        self.data = list(range(1, n + 1))
        random.shuffle(self.data)
        self.colors = {}
        self.draw()

    def draw(self):
        self.canvas.delete("all")
        n = len(self.data)
        if n == 0:
            return
        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()
        margin = 20
        slot = w / n
        gap = 1 if slot > 4 else 0
        biggest = max(self.data)
        for i, value in enumerate(self.data):
            x0 = i * slot + gap
            x1 = (i + 1) * slot - gap
            bar_h = (value / biggest) * (h - margin)
            self.canvas.create_rectangle(x0, h - bar_h, x1, h,
                                         fill=self.colors.get(i, BAR), outline="")


def main():
    try:
        from ctypes import windll
        windll.shcore.SetProcessDpiAwareness(1)
    except Exception:
        pass
    root = tk.Tk()
    App(root)
    root.mainloop()


if __name__ == "__main__":
    main()