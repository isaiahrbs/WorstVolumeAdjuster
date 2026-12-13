# WorstVolumeAdjuster

A deliberately bad volume control for Linux: move the mouse to turn the volume up, stop moving and it fades back down.

![Personal project](https://img.shields.io/badge/personal-project-lightgrey?style=flat) ![Python](https://img.shields.io/badge/Python-3-3776AB?style=flat) ![Linux](https://img.shields.io/badge/platform-Linux%20%2F%20PulseAudio-lightgrey?style=flat)

## Overview

A joke project based on the "worst volume slider" idea, used as an excuse to learn how a Python program can talk to the Linux sound server, listen to global mouse events and run a background thread next to a GUI. Tested on Linux Mint with PulseAudio.

## Features

- Small Tkinter window with a single ON / OFF button
- While ON, every mouse movement raises the volume of all output devices by 2 %
- With no movement, the volume drops by 0.5 % roughly every 5 ms, so it quickly falls to zero
- Volume is clamped between 0 % and 100 %

## How it works

- `TerribleVolume.py` creates the Tkinter window, opens a connection with `pulsectl.Pulse`, and gets the list of audio outputs (sinks) with `sink_list()`.
- `source/definitions.py`:
  - `onButtonClicked()` toggles the button label and starts `volume_loop()` in a daemon `threading.Thread`, so the GUI stays responsive.
  - `volume_loop()` starts a `pynput` mouse listener that sets a shared flag on every move. The loop reads the current volume of each sink (average of its channels), raises or lowers it depending on the flag, and writes it back with `volume_set_all_chans()`.
  - The ON/OFF state and the "mouse moved" flag are one-element lists, so the thread and the GUI callback share the same mutable value.
- `include/VolumeClass.py` holds the `VolumeControl` object that carries the PulseAudio connection.

## Build & run

Requirements: Linux with PulseAudio (or PipeWire with its PulseAudio layer), Python 3, Tkinter, and an X11 session for `pynput`.

```bash
pip install pulsectl pynput
python3 TerribleVolume.py
```

A PyInstaller spec file is included to build a single executable:

```bash
pip install pyinstaller
pyinstaller TerribleVolume.spec
./dist/TerribleVolume
```

## Project structure

```
.
├── TerribleVolume.py        # entry point, Tkinter window
├── source/definitions.py    # button callback and volume loop
├── include/VolumeClass.py   # PulseAudio connection holder
└── TerribleVolume.spec      # PyInstaller build config
```

## What I learned

- Controlling system audio from code through the PulseAudio API (`pulsectl`).
- Capturing global input events with `pynput`, outside of the application window.
- Running a worker thread alongside a Tkinter main loop, and sharing state between them.
- Packaging a Python script into a standalone executable with PyInstaller.
