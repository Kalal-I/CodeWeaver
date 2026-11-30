# CodeWeaver

CodeWeaver is a visual, Scratch-style programming application for Python. It lets
users place and control image-based objects using a block-like interface instead
of manually writing movement and collision logic.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![GUI](https://img.shields.io/badge/GUI-CustomTkinter%20%2B%20Tkinter-green)

## Features

- One visual command tab per object
- Position and directional movement commands
- Keyboard controls
- Repeat and forever loops
- Object and canvas-edge collision handling
- Object deletion and edge restart behavior
- Save and load project configurations
- Independent movement for different objects

## How It Works

The interface builds each object’s behavior as a nested list of command codes.
For example:

- `0` — place at coordinates
- `1` to `4` — move right, left, down, or up
- `5` — respond to a key
- `6` / `7` — repeat for a count / repeat forever
- `8` — restart at the edge
- `9` / `10` — delete or stop
- `11` to `13` — object-collision actions

When **Start** is pressed:

1. Existing canvas objects are removed and recreated from `image_list`.
2. Every object is matched with the command list in its tab.
3. `searching_the_list` interprets that object’s commands.
4. Movement functions update the object through `Tkinter.Canvas.move`.
5. Collision checks stop movement or trigger delete/restart behavior.

The UI uses CustomTkinter, while the `Canvas` and object images are managed with
Tkinter and Pillow.

## Threading Between Objects

CodeWeaver uses Python `threading` for staggered movement, particularly in loop
blocks. Functions such as `staggered_move_right`, `staggered_move_left`,
`staggered_move_up`, and `staggered_move_down` launch as threads:

```python
threading.Thread(
    target=staggered_move_right,
    args=(imgObj, steps)
).start()
```

This prevents one object’s movement loop from blocking the movement of another
object. It also allows looped movement to run separately from the main Tkinter
event loop, which normally waits for button and keyboard events.

For example, the red ball can move in a `Repeat forever` block while the main
character moves from a separate object tab or keyboard binding.

> The threads perform UI canvas updates, so Tkinter operations are also routed
> through the main application where possible through `main_window.update()` and
> scheduled callbacks.

## Requirements

- Windows or another desktop Python environment
- Python 3.9 or newer
- CustomTkinter
- Pillow

Tkinter is included with standard Python installations on most systems.

## Installation

```powershell
python -m pip install customtkinter pillow
```

## Run

```powershell
python CodeWeaver.py
```

## Use

1. Click **Add image** and select `red_ball` or `main_character`.
2. Enter the object size and initial `(x, y)` position.
3. Select commands from the command panel.
4. Enter each command’s requested value.
5. Click **Start** to run all object tabs.
6. Click **Stop** to recreate objects at their initial positions.

The bundled `red_ball.png` and `main_character.png` files are used by the image
dropdown. Project data is saved in and loaded from the repository’s
`Projects.txt` file.

## Project Structure

```text
CodeWeaver/
├── CodeWeaver.py       # GUI, command interpreter, movement, and collisions
├── Projects.txt        # Saved project configurations
├── red_ball.png        # Bundled image asset
├── main_character.png  # Bundled image asset
└── README.md
```
