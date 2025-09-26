import threading # using a thread to go in a while true loop
import time
from pynput import mouse

def volume_loop(vc, sinks, volume_Running, mouse_Moved):
    def on_mouse_move(x, y):
        mouse_Moved[0] = True

    listener = mouse.Listener(on_move=on_mouse_move)
    listener.start()

    while volume_Running[0]:
        for sink in sinks:
            current_vol = float(sum(sink.volume.values)) / len(sink.volume.values)
            if mouse_Moved[0]:
                new_vol = min(1, current_vol + 0.02)  # Increase by 1%
                mouse_Moved[0] = False
            else:
                time.sleep(0.005)
                new_vol = max(0, current_vol - 0.005)  # Decrease by 0.5%
            vc.pulseObject.volume_set_all_chans(sink, new_vol)
        # time.sleep(0.1)
    

def on_mouse_move(x, y):
    mouse_moved = True

listener = mouse.Listener(on_move=on_mouse_move)
listener.start()

# ----- definition of the button ----- #

def onButtonClicked(vc, button, sinks, volume_Running, mouse_Moved):
    if button["text"] == "OFF":
        button.config(text="ON")
        volume_Running[0] = True
        threading.Thread(target=volume_loop, args=(vc, sinks, volume_Running, mouse_Moved), daemon=True).start()
    else:
        button.config(text="OFF")
        volume_Running[0] = False