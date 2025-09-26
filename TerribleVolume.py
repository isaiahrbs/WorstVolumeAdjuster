import pulsectl
import tkinter as tk
from include import VolumeClass
from source import definitions

# ----- create & set up window ----- #
root = tk.Tk()

root.title("TerribleVolume")
root.configure(background="black")
root.minsize(200, 200)
root.maxsize(500, 500)
root.geometry("300x300+50+50")


# ----- create & set up list of all volume tracks on system ----- #

vc = VolumeClass.VolumeControl() # i created the object
vc.pulseObject = pulsectl.Pulse('volume-control') # pulseObject contient tout ce que pulse a
sinks = vc.pulseObject.sink_list() # gets list of all volume system channels 

# --- tools --- #

volume_Running = [False] # [] makes it becomes a reference
mouse_Moved = [False]

# --- adding a button --- #

button = tk.Button(root, text="OFF")
button.config(command=lambda: definitions.onButtonClicked(vc, button, sinks, volume_Running, mouse_Moved))
button.pack()


root.mainloop()

