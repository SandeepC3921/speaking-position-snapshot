
import tkinter as tk
from tkinter import ttk

SCENES = [
    {
        "line": "Welcome, everyone. The show is about to begin.",
        "speaker": "Maya",
        "position": "CENTER",
        "direction": "Maya steps to center stage and addresses the audience."
    },
    {
        "line": "I will check the props before the curtain rises.",
        "speaker": "Arun",
        "position": "LEFT",
        "direction": "Arun moves to stage left near the prop table."
    },
    {
        "line": "The lights are ready. We can start now.",
        "speaker": "Leah",
        "position": "RIGHT",
        "direction": "Leah stands at stage right beside the lighting control area."
    },
    {
        "line": "Please take your places for the final scene.",
        "speaker": "Maya",
        "position": "UPSTAGE",
        "direction": "Maya moves toward the back of the stage."
    },
    {
        "line": "I am ready for my cue.",
        "speaker": "Arun",
        "position": "DOWNSTAGE",
        "direction": "Arun moves close to the audience at the front of the stage."
    },
    {
        "line": "And now, let the performance begin!",
        "speaker": "Leah",
        "position": "CENTER",
        "direction": "Leah returns to center stage for the closing cue."
    },
]

ACTORS = ["Maya", "Arun", "Leah"]

POSITIONS = {
    "LEFT": (0.22, 0.50),
    "CENTER": (0.50, 0.50),
    "RIGHT": (0.78, 0.50),
    "UPSTAGE": (0.50, 0.23),
    "DOWNSTAGE": (0.50, 0.77)
}

COLORS = {
    "Maya": "#ffd166",
    "Arun": "#8be9fd",
    "Leah": "#ff9fbc"
}


class App:

    def __init__(self, root):
        self.root = root
        root.title("Speaking Position Snapshot")
        root.geometry("1100x700")
        root.minsize(850, 580)
        root.configure(bg="#08152f")

        self.index = 0

        self.build()
        self.render()

    def build(self):

        header = tk.Frame(self.root, bg="#08152f")
        header.pack(fill="x", padx=22, pady=(18, 8))

        tk.Label(
            header,
            text="SPEAKING POSITION SNAPSHOT",
            font=("Segoe UI", 22, "bold"),
            fg="#55d9ff",
            bg="#08152f"
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Step through dialogue and track each speaker's position onstage",
            fg="#b8cbe8",
            bg="#08152f"
        ).pack(anchor="w", pady=4)

        stats = tk.Frame(self.root, bg="#08152f")
        stats.pack(fill="x", padx=22, pady=8)

        self.stat_line = self.stat(stats, "CURRENT LINE")
        self.stat_speaker = self.stat(stats, "CURRENT SPEAKER")
        self.stat_position = self.stat(stats, "STAGE POSITION")

        body = tk.Frame(self.root, bg="#08152f")
        body.pack(fill="both", expand=True, padx=22, pady=10)

        left = tk.Frame(body, bg="#102b58", width=320)
        left.pack(side="left", fill="y", padx=(0, 12))
        left.pack_propagate(False)

        tk.Label(
            left,
            text="DIALOGUE CONTROLS",
            font=("Segoe UI", 13, "bold"),
            fg="#67e4ff",
            bg="#102b58"
        ).pack(anchor="w", padx=16, pady=(18, 12))

        tk.Label(
            left,
            text="Select a dialogue line",
            fg="white",
            bg="#102b58"
        ).pack(anchor="w", padx=16)

        self.combo = ttk.Combobox(
            left,
            state="readonly",
            values=[
                f"Line {i+1}: {s['speaker']}"
                for i, s in enumerate(SCENES)
            ]
        )

        self.combo.pack(fill="x", padx=16, pady=(6, 16))
        self.combo.bind("<<ComboboxSelected>>", self.choose)

        tk.Label(
            left,
            text="CURRENT DIALOGUE",
            fg="#9bdfff",
            bg="#102b58",
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", padx=16)

        self.dialogue = tk.Label(
            left,
            text="",
            wraplength=270,
            justify="left",
            fg="white",
            bg="#17477e",
            padx=12,
            pady=16,
            font=("Segoe UI", 12)
        )

        self.dialogue.pack(fill="x", padx=16, pady=(6, 16))

        tk.Label(
            left,
            text="STAGE DIRECTION",
            fg="#9bdfff",
            bg="#102b58",
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", padx=16)

        self.direction = tk.Label(
            left,
            text="",
            wraplength=270,
            justify="left",
            fg="#d9eaff",
            bg="#153b6c",
            padx=12,
            pady=14
        )

        self.direction.pack(fill="x", padx=16, pady=(6, 14))

        tk.Button(
            left,
            text="◀ PREVIOUS",
            command=self.previous,
            bg="#2476c9",
            fg="white",
            relief="flat",
            padx=10,
            pady=9
        ).pack(side="bottom", fill="x", padx=16, pady=(4, 8))

        tk.Button(
            left,
            text="NEXT ▶",
            command=self.next,
            bg="#00a9b7",
            fg="#06213d",
            relief="flat",
            padx=10,
            pady=9
        ).pack(side="bottom", fill="x", padx=16, pady=4)

        tk.Button(
            left,
            text="RESET SCENE",
            command=self.reset,
            bg="#f5c451",
            fg="#17243c",
            relief="flat",
            padx=10,
            pady=8
        ).pack(side="bottom", fill="x", padx=16, pady=4)

        right = tk.Frame(body, bg="#0d2450")
        right.pack(side="left", fill="both", expand=True)

        tk.Label(
            right,
            text="ACTOR POSITION MAP",
            font=("Segoe UI", 14, "bold"),
            fg="#67e4ff",
            bg="#0d2450"
        ).pack(pady=12)

        self.canvas = tk.Canvas(
            right,
            bg="#102e62",
            highlightthickness=0
        )

        self.canvas.pack(
            fill="both",
            expand=True,
            padx=14,
            pady=(0, 10)
        )

        self.canvas.bind(
            "<Configure>",
            lambda e: self.draw_stage()
        )

        self.status = tk.Label(
            right,
            text="",
            fg="#c6eaff",
            bg="#0d2450",
            font=("Segoe UI", 10, "bold")
        )

        self.status.pack(pady=10)

        tk.Label(
            self.root,
            text="Tip: Use Previous / Next or the line selector to explore the scene.",
            fg="#8eaed4",
            bg="#08152f"
        ).pack(pady=(0, 10))

    def stat(self, parent, title):

        card = tk.Frame(
            parent,
            bg="#123b78",
            padx=16,
            pady=9
        )

        card.pack(
            side="left",
            expand=True,
            fill="x",
            padx=5
        )

        tk.Label(
            card,
            text=title,
            fg="#a8d9ff",
            bg="#123b78",
            font=("Segoe UI", 8, "bold")
        ).pack()

        value = tk.Label(
            card,
            text="—",
            fg="#ffd166",
            bg="#123b78",
            font=("Segoe UI", 15, "bold")
        )

        value.pack(pady=3)

        return value

    def draw_stage(self):

        c = self.canvas
        c.delete("all")

        w = max(c.winfo_width(), 500)
        h = max(c.winfo_height(), 350)

        for x in range(20, w, 35):
            c.create_line(
                x, 15, x, h-15,
                fill="#1a477f"
            )

        for y in range(15, h, 35):
            c.create_line(
                15, y, w-15, y,
                fill="#1a477f"
            )

        c.create_rectangle(
            25, 25, w-25, h-35,
            outline="#61d9ef",
            width=3
        )

        c.create_text(
            w/2, 42,
            text="UPSTAGE",
            fill="#8fb9e8",
            font=("Segoe UI", 9, "bold")
        )

        c.create_text(
            w/2, h-48,
            text="DOWNSTAGE  •  AUDIENCE",
            fill="#8fb9e8",
            font=("Segoe UI", 9, "bold")
        )

        scene = SCENES[self.index]
        active = scene["speaker"]

        px, py = POSITIONS[scene["position"]]
        ax, ay = px*w, py*h

        c.create_oval(
            ax-34, ay-34,
            ax+34, ay+34,
            outline="#fff1a8",
            width=4
        )

        standby = {
            "Maya": (0.22, 0.76),
            "Arun": (0.50, 0.76),
            "Leah": (0.78, 0.76)
        }

        for actor in ACTORS:

            if actor == active:
                x, y, r = ax, ay, 19

            else:
                x = standby[actor][0] * w
                y = standby[actor][1] * h

                if abs(x-ax) < 65 and abs(y-ay) < 65:
                    y = min(h-90, y+55)

                r = 14

            c.create_oval(
                x-r, y-r,
                x+r, y+r,
                fill=COLORS[actor],
                outline="white",
                width=2
            )

            c.create_text(
                x, y,
                text=actor[0],
                fill="#173052",
                font=("Segoe UI", 10, "bold")
            )

            c.create_text(
                x, y+29,
                text=actor,
                fill="white",
                font=("Segoe UI", 9, "bold")
            )

        c.create_text(
            w-105, 70,
            text=f"ACTIVE: {active}",
            fill="#fff1a8",
            font=("Segoe UI", 10, "bold")
        )

    def render(self):

        s = SCENES[self.index]

        self.stat_line.config(
            text=f"{self.index+1} / {len(SCENES)}"
        )

        self.stat_speaker.config(
            text=s["speaker"]
        )

        self.stat_position.config(
            text=s["position"]
        )

        self.dialogue.config(
            text=f'“{s["line"]}”'
        )

        self.direction.config(
            text=s["direction"]
        )

        self.combo.current(self.index)

        self.status.config(
            text=f'{s["speaker"]} is speaking at {s["position"]} stage.'
        )

        self.draw_stage()

    def choose(self, _event=None):

        if self.combo.current() >= 0:
            self.index = self.combo.current()
            self.render()

    def previous(self):

        if self.index > 0:
            self.index -= 1
            self.render()

    def next(self):

        if self.index < len(SCENES) - 1:
            self.index += 1
            self.render()

    def reset(self):

        self.index = 0
        self.render()


if __name__ == "__main__":

    root = tk.Tk()
    App(root)
    root.mainloop()
