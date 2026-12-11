
# Speaking Position Snapshot

A theatre dialogue and blocking visualizer built with Python 3 and Tkinter.

## Features

- Select dialogue lines from a dropdown.
- Previous and Next navigation.
- Current speaker and stage-position summary.
- Stage map with the active speaker highlighted.
- Dialogue and stage-direction panels.
- Reset Scene control.
- Responsive stage redraw when the window is resized.

## Requirements

- Python 3.9+
- Tkinter (usually included with Python).
- No third-party packages required.

## Run

Open a terminal in this folder and run:

```bash
python main.py
```

On some Linux distributions, install Tkinter separately:

```bash
sudo apt install python3-tk
```

## How to use

1. Launch the app.
2. Choose a line from the dropdown or use Previous / Next.
3. Read the dialogue and stage direction.
4. Find the highlighted speaker on the stage map.
5. Select Reset Scene to return to the first line.

## Project structure

```text
Speaking_Position_Snapshot/
├── main.py
├── README.md
└── IBMBobUsage.md
```

The sample scene uses Maya, Arun, and Leah.

Edit the SCENES, POSITIONS, and COLORS data in main.py to customize it.
