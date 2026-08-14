import psutil
from tkinter import *
from tkinter import messagebox
import ctypes
import sys
import os

# Fix taskbar icon grouping
ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("battery.app.v1")

# 🔥 Resource path (for EXE + normal run)
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

root = Tk()
root.geometry("250x120")
root.title("Battery Monitor")

# ✅ Safe icon loading (no crash)
icon_path = resource_path("icon.ico")

try:
    root.iconbitmap(icon_path)  # taskbar icon (Windows)
except:
    pass

try:
    icon_img = PhotoImage(file=icon_path)
    root.iconphoto(True, icon_img)  # window icon
except:
    pass

# Label to show live battery info
label = Label(root, text="", font=("Arial", 12))
label.pack(pady=20)

last_state = None  # prevents repeated popups


def check_battery():
    global last_state

    battery = psutil.sensors_battery()
    percent = battery.percent
    plugged = battery.power_plugged

    # Update UI text
    status = "Charging ⚡" if plugged else "On Battery 🔋"
    label.config(text=f"{percent}% - {status}")

    state = None

    # ⚠️ Low battery
    if 20 <= percent <= 30 and not plugged:
        state = "low"
        if last_state != state:
            messagebox.showinfo("Warning", "Plug in charger soon.")

    # 🚨 Critical battery
    elif percent < 20 and not plugged:
        state = "critical"
        if last_state != state:
            messagebox.showwarning("Warning", "Plug in charger immediately!")

    # 🔌 High charge
    elif 80 <= percent <= 90 and plugged:
        state = "high"
        if last_state != state:
            messagebox.showinfo("Warning", "Unplug charger soon.")

    # ⚡ Full charge
    elif percent > 90 and plugged:
        state = "full"
        if last_state != state:
            messagebox.showwarning("Warning", "Unplug charger immediately!")

    last_state = state

    root.after(5000, check_battery)


check_battery()
root.mainloop()