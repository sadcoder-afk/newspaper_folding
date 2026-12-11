import tkinter as tk

class NewspaperFoldApp:
    def __init__(self, root):
        self.root = root
        self.root.title("07. Newspaper Folding Path Preview")
        self.root.geometry("450x400")

        self.step = 0 # 0: Open, 1: Half-Fold, 2: Quarter-Fold

        ctrl = tk.Frame(root)
        ctrl.pack(pady=10)

        tk.Button(ctrl, text="Next Fold Step", command=self.next_step).pack(side=tk.LEFT, padx=5)
        tk.Button(ctrl, text="Reset / Undo", command=self.reset).pack(side=tk.LEFT, padx=5)

        self.step_label = tk.Label(root, text="Step 0: Fully Opened Newspaper", font=("Arial", 11, "bold"))
        self.step_label.pack(pady=5)

        self.canvas = tk.Canvas(root, width=350, height=250, bg="#e0e0e0")
        self.canvas.pack(pady=10)
        self.draw()

    def next_step(self):
        if self.step < 2:
            self.step += 1
            self.draw()

    def reset(self):
        self.step = 0
        self.draw()

    def draw(self):
        self.canvas.delete("all")
        cx, cy = 175, 125

        if self.step == 0:
            self.step_label.config(text="Step 0: Fully Opened (4 Panels)")
            self.canvas.create_rectangle(cx-140, cy-80, cx+140, cy+80, fill="white", outline="black")
            self.canvas.create_line(cx, cy-80, cx, cy+80, dash=(4, 4))
            self.canvas.create_line(cx-140, cy, cx+140, cy, dash=(4, 4))
            self.canvas.create_text(cx-70, cy-40, text="Page 1")
            self.canvas.create_text(cx+70, cy-40, text="Page 2")
            self.canvas.create_text(cx-70, cy+40, text="Page 3")
            self.canvas.create_text(cx+70, cy+40, text="Page 4")

        elif self.step == 1:
            self.step_label.config(text="Step 1: Half-Fold (Vertical Fold)")
            self.canvas.create_rectangle(cx-70, cy-80, cx+70, cy+80, fill="#e6f2ff", outline="black", width=2)
            self.canvas.create_line(cx-70, cy, cx+70, cy, dash=(4, 4))
            self.canvas.create_text(cx, cy-40, text="Page 1 / 2")
            self.canvas.create_text(cx, cy+40, text="Page 3 / 4")

        elif self.step == 2:
            self.step_label.config(text="Step 2: Quarter-Fold (Compact)")
            self.canvas.create_rectangle(cx-70, cy-40, cx+70, cy+40, fill="#b3d9ff", outline="black", width=3)
            self.canvas.create_text(cx, cy, text="Front Cover\n(Quarter Size)", font=("Arial", 10, "bold"))

if __name__ == "__main__":
    root = tk.Tk()
    app = NewspaperFoldApp(root)
    root.mainloop()
