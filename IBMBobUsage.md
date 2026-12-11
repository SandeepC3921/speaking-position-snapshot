
# IBM Bob Usage Guide — Speaking Position Snapshot

## Goal

Create and maintain a Python Tkinter desktop application that steps through theatre dialogue and highlights the current speaker's position onstage.

## Technology

- Python 3
- Tkinter
- Tkinter Canvas

## Project files

- `main.py` — Complete application source.
- `README.md` — Setup and usage.
- `IBMBobUsage.md` — This guide.

## Suggested workflow

1. Open this project folder in the development environment.
2. Ask IBM Bob to inspect main.py and explain the scene data and drawing logic.
3. Make changes in small increments.
4. Run `python main.py` after each change.
5. Verify the line selector, Previous, Next, stage highlight, and Reset Scene controls.
6. Update the README whenever behavior or setup changes.

## Example prompts

### Understand the code

Explain how the SCENES list connects dialogue, speaker names, stage positions, and stage directions.

### Add a line

Add a new dialogue entry with a valid speaker, stage position, and direction. Preserve navigation and rendering behavior.

### Improve the stage map

Improve actor markers and stage labels while keeping the canvas responsive when the window is resized. Do not remove existing controls.

### Review

Review the app for runtime errors. Check dropdown selection, Previous, Next, active speaker highlighting, and Reset Scene.

## Acceptance checklist

- [ ] App starts with `python main.py`.
- [ ] First dialogue line appears at launch.
- [ ] Dropdown selection updates the current line.
- [ ] Previous and Next navigate correctly.
- [ ] Current speaker is highlighted on the map.
- [ ] Speaker and position summary updates.
- [ ] Reset Scene returns to line 1.
- [ ] Resizing redraws the stage.

Do not claim a feature is tested until it has been run locally.

Keep the implementation dependency-free unless a new requirement is approved.
