import tkinter as tk

_figures = []

class Axes:
    transAxes = None

    def __init__(self):
        self.clear()

    def clear(self):
        self.lines = []
        self.fills = []
        self.texts = []
        self.title_text = ""
        self.xlabel_text = ""
        self.ylabel_text = ""
        self.has_grid = False
        self.has_legend = False

    def plot(self, x, y, color="blue", lw=2, label=None, **kwargs):
        self.lines.append({
            "x": list(x),
            "y": list(y),
            "color": color,
            "lw": lw,
            "label": label
        })

    def fill_between(self, x, y1, y2=0, color="lightblue", alpha=0.3, label=None, **kwargs):
        y2_list = [y2] * len(x) if isinstance(y2, (int, float)) else list(y2)
        self.fills.append({
            "x": list(x),
            "y1": list(y1),
            "y2": y2_list,
            "color": color,
            "label": label
        })

    def set(self, title=None, xlabel=None, ylabel=None, **kwargs):
        if title is not None:
            self.title_text = title
        if xlabel is not None:
            self.xlabel_text = xlabel
        if ylabel is not None:
            self.ylabel_text = ylabel

    def grid(self, visible=True, **kwargs):
        self.has_grid = visible

    def legend(self, loc="upper right", **kwargs):
        self.has_legend = True

    def text(self, x, y, s, **kwargs):
        self.texts.append({"x": x, "y": y, "s": s})

class Figure:
    def __init__(self, figsize=(8, 6)):
        self.width = int(figsize[0] * 100)
        self.height = int(figsize[1] * 100)
        self.ax = Axes()
        self.root = None
        self.canvas = None

    def _render(self, visible=True):
        if self.root is None:
            self.root = tk.Tk()
            if not visible:
                self.root.withdraw()
            self.root.title(self.ax.title_text or "Gráfica")
            self.canvas = tk.Canvas(self.root, width=self.width, height=self.height, bg="white")
            self.canvas.pack()
        elif visible:
            self.root.deiconify()

        c = self.canvas
        c.delete("all")
        m_left, m_right, m_top, m_bottom = 70, 40, 50, 60
        w_plot = self.width - m_left - m_right
        h_plot = self.height - m_top - m_bottom

        all_x = [val for l in self.ax.lines for val in l["x"]]
        all_y = [val for l in self.ax.lines for val in l["y"]] + [0]
        if not all_x:
            return

        min_x, max_x = min(all_x), max(all_x)
        min_y, max_y = min(all_y), max(all_y) * 1.1
        rx = max_x - min_x or 1.0
        ry = max_y - min_y or 1.0

        def to_px(x, y):
            px = m_left + ((x - min_x) / rx) * w_plot
            py = (self.height - m_bottom) - ((y - min_y) / ry) * h_plot
            return px, py

        for i in range(6):
            gx = m_left + (i / 5) * w_plot
            gy = m_top + (i / 5) * h_plot
            if self.ax.has_grid:
                c.create_line(gx, m_top, gx, self.height - m_bottom, fill="#e5e7eb", dash=(4, 4))
                c.create_line(m_left, gy, self.width - m_right, gy, fill="#e5e7eb", dash=(4, 4))
            val_x = min_x + (i / 5) * rx
            val_y = max_y - (i / 5) * ry
            c.create_text(gx, self.height - m_bottom + 15, text=f"{val_x:.1f}", font=("Arial", 9))
            c.create_text(m_left - 25, gy, text=f"{val_y:.1f}", font=("Arial", 9))

        for f in self.ax.fills:
            poly = []
            for x, y in zip(f["x"], f["y1"]):
                poly.extend(to_px(x, y))
            for x, y in reversed(list(zip(f["x"], f["y2"]))):
                poly.extend(to_px(x, y))
            if len(poly) >= 6:
                c.create_polygon(poly, fill=f["color"], stipple="gray25", outline="")

        for l in self.ax.lines:
            pts = []
            for x, y in zip(l["x"], l["y"]):
                pts.extend(to_px(x, y))
            if len(pts) >= 4:
                c.create_line(pts, fill=l["color"], width=l["lw"])

        c.create_rectangle(m_left, m_top, self.width - m_right, self.height - m_bottom, outline="black")
        c.create_text(self.width / 2, 25, text=self.ax.title_text, font=("Arial", 12, "bold"))
        c.create_text(self.width / 2, self.height - 20, text=self.ax.xlabel_text, font=("Arial", 10))
        c.create_text(20, self.height / 2, text=self.ax.ylabel_text, angle=90, font=("Arial", 10))

        for t in self.ax.texts:
            tx = m_left + t["x"] * w_plot
            ty = (self.height - m_bottom) - t["y"] * h_plot
            lineas = t["s"].split("\n")
            box_w = max(len(line) for line in lineas) * 8 + 20
            box_h = len(lineas) * 18 + 12
            c.create_rectangle(tx - 6, ty - 6, tx + box_w, ty + box_h, fill="white", outline="#0284c7")
            c.create_text(tx, ty, text=t["s"], anchor="nw", font=("Arial", 10))

        if self.ax.has_legend:
            items = []
            for l in self.ax.lines:
                if l["label"]:
                    items.append(("line", l["color"], l["label"]))
            for f in self.ax.fills:
                if f["label"]:
                    items.append(("fill", f["color"], f["label"]))

            if items:
                box_w = max(len(it[2]) for it in items) * 7 + 50
                box_h = len(items) * 20 + 10
                lx = self.width - m_right - box_w - 10
                ly = m_top + 12
                c.create_rectangle(lx, ly, lx + box_w, ly + box_h, fill="white", outline="#cbd5e1")
                for idx, (kind, color, text) in enumerate(items):
                    cy = ly + 15 + idx * 20
                    if kind == "line":
                        c.create_line(lx + 10, cy, lx + 30, cy, fill=color, width=2)
                    else:
                        c.create_rectangle(lx + 10, cy - 5, lx + 30, cy + 5, fill=color, outline="")
                    c.create_text(lx + 38, cy, text=text, anchor="w", font=("Arial", 9))

        self.root.update()

    def tight_layout(self):
        pass

    def savefig(self, filename, **kwargs):
        self._render(visible=False)
        ps_name = filename.rsplit(".", 1)[0] + ".eps"
        self.canvas.postscript(file=ps_name, colormode="color")

def subplots(figsize=(8, 6)):
    fig = Figure(figsize=figsize)
    _figures.append(fig)
    return fig, fig.ax

def show():
    for fig in _figures:
        fig._render(visible=True)
    if _figures and _figures[-1].root:
        _figures[-1].root.mainloop()
    _figures.clear()

def close(fig=None):
    if fig is not None:
        if fig.root is not None:
            try:
                fig.root.destroy()
            except tk.TclError:
                pass
            fig.root = None
        if fig in _figures:
            _figures.remove(fig)