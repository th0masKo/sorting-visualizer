import random
import time
import tkinter as tk
from tkinter import ttk

from algorithms import ALGORITHMS, INFO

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
        self.gen = None
        self.running = False
        self.finished = False
        self.after_id = None
        self.compares = 0
        self.writes = 0
        self.elapsed = 0.0
        self.t0 = None
        root.title("Sorting Algorithm Visualizer")
        root.geometry("1000x620")
        root.minsize(700, 450)
        root.configure(bg=BG)
        self.build_styles()
        self.build_controls()
        self.build_stats()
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
        self.algo = ttk.Combobox(bar, values=list(ALGORITHMS), state="readonly", width=14)
        self.algo.current(0)
        self.algo.bind("<<ComboboxSelected>>", lambda event: self.generate())
        self.algo.pack(side="left", padx=(0, 16))

        ttk.Label(bar, text="Size").pack(side="left", padx=(0, 6))
        self.size = tk.DoubleVar(value=60)
        ttk.Scale(bar, from_=10, to=200, variable=self.size, orient="horizontal",
                  length=110, command=self.on_size_change).pack(side="left")
        self.size_label = ttk.Label(bar, text="60", width=4)
        self.size_label.pack(side="left", padx=(6, 16))

        ttk.Button(bar, text="Generate", command=self.generate).pack(side="left", padx=(0, 16))
        ttk.Button(bar, text="Start", command=self.start).pack(side="left", padx=(0, 6))
        ttk.Button(bar, text="Pause", command=self.pause).pack(side="left", padx=(0, 6))
        ttk.Button(bar, text="Step", command=self.step_once).pack(side="left", padx=(0, 16))

        ttk.Label(bar, text="Speed").pack(side="left", padx=(0, 6))
        self.speed = tk.DoubleVar(value=50)
        ttk.Scale(bar, from_=1, to=100, variable=self.speed, orient="horizontal",
                  length=100).pack(side="left")

    def build_canvas(self):
        self.canvas = tk.Canvas(self.root, bg=BG, highlightthickness=0)
        self.canvas.pack(side="top", fill="both", expand=True)
        self.canvas.bind("<Configure>", lambda event: self.draw())

    def on_size_change(self, value):
        self.size_label.config(text=str(int(float(value))))
        if self.ready:
            self.generate()

    def generate(self):
        self.reset_run()
        n = int(self.size.get())
        self.data = list(range(1, n + 1))
        random.shuffle(self.data)
        self.draw()

    def pause(self):
        if self.running and self.t0 is not None:
            self.elapsed += time.perf_counter() - self.t0
            self.t0 = None
        self.running = False
        if self.after_id is not None:
            self.root.after_cancel(self.after_id)
            self.after_id = None

    def reset_run(self):
        self.pause()
        self.gen = None
        self.finished = False
        self.colors = {}
        self.compares = 0
        self.writes = 0
        self.elapsed = 0.0
        self.t0 = None

    def prepare(self):
        if self.finished:
            self.generate()
        if self.gen is None:
            self.gen = ALGORITHMS[self.algo.get()](self.data)

    def start(self):
        if self.running:
            return
        self.prepare()
        self.running = True
        self.t0 = time.perf_counter()
        self.tick()

    def step_once(self):
        if self.running:
            return
        self.prepare()
        if self.advance():
            self.draw()

    def tick(self):
        if not self.running:
            return
        batch = 1 + int(self.speed.get()) // 25
        for _ in range(batch):
            if not self.advance():
                return
        self.draw()
        delay = max(4, int(400 / self.speed.get()))
        self.after_id = self.root.after(delay, self.tick)

    def advance(self):
        try:
            kind, i, j = next(self.gen)
        except StopIteration:
            kind, i, j = "done", None, None
        if kind == "done":
            self.finish()
            return False
        if kind == "compare":
            self.compares += 1
            self.colors = {i: COMPARE, j: COMPARE}
        elif kind == "swap":
            self.writes += 1
            self.colors = {i: SWAP, j: SWAP}
        else:
            self.writes += 1
            self.colors = {i: SWAP}
        return True

    def finish(self):
        self.pause()
        self.gen = None
        self.finished = True
        self.colors = {k: SORTED for k in range(len(self.data))}
        self.draw()
    
    def build_stats(self):
        panel = ttk.Frame(self.root, padding=10)
        panel.pack(side="bottom", fill="x")
        self.stats_var = tk.StringVar()
        self.info_var = tk.StringVar()
        ttk.Label(panel, textvariable=self.stats_var, font=("Consolas", 11)).pack(side="top", anchor="w")
        ttk.Label(panel, textvariable=self.info_var, font=("Consolas", 11)).pack(side="top", anchor="w", pady=(4, 0))

    def refresh_stats(self):
        t = self.elapsed
        if self.running and self.t0 is not None:
            t += time.perf_counter() - self.t0
        self.stats_var.set(
            f"Comparisons: {self.compares:<8} Swaps/Writes: {self.writes:<8} Time: {t:6.2f}s"
        )
        best, avg, worst, space, stable = INFO[self.algo.get()]
        self.info_var.set(
            f"Best {best} | Average {avg} | Worst {worst} | Space {space} | Stable: {stable}"
        )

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
            self.canvas.create_rectangle(x0, h - bar_h, x1, h, fill=self.colors.get(i, BAR), outline="")
            self.refresh_stats()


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