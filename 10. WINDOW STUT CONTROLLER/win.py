# This program creates a simple GUI application to manage system power states.
# It uses Python's built-in `tkinter` library for the graphical interface
# and the `os` module to execute system commands.

import tkinter as tk
from tkinter import messagebox
import os

def restart_system():
    """Restarts the computer immediately."""
    # os.system() runs a command line command in a subshell.
    # On Windows, 'shutdown /r /t 1' means:
    # /r: restart
    # /t 1: force a 1-second delay before restarting.
    os.system("shutdown /r /t 1")

def restart_with_delay():
    """Restarts the computer after a 20-second delay."""
    # /t 20 sets the delay to 20 seconds.
    os.system("shutdown /r /t 20")

def log_out_system():
    """Logs the current user out."""
    # On Windows, 'shutdown -l' logs out the user.
    os.system("shutdown -l")

def shutdown_system():
    """Shuts down the computer immediately."""
    # On Windows, 'shutdown /s /t 1' means:
    # /s: shut down
    # /t 1: force a 1-second delay.
    os.system("shutdown /s /t 1")

# Create the main application window.
root = tk.Tk()
root.title("Shutdown App")
# Set the window size and background color.
root.geometry("500x500")
root.config(bg="#34495e")  # A nice dark blue color

# --- Create and place the buttons ---

# Restart button
restart_button = tk.Button(
    root,
    text="Restart",
    font=("Arial", 20, "bold"),
    bg="#2ecc71",  # A nice green color
    fg="white",
    relief=tk.RAISED,
    cursor="hand2",
    command=restart_system
)
restart_button.pack(pady=20, ipadx=10, ipady=5)

# Restart with delay button
restart_delay_button = tk.Button(
    root,
    text="Restart in 20s",
    font=("Arial", 20, "bold"),
    bg="#f1c40f",  # A nice yellow color
    fg="white",
    relief=tk.RAISED,
    cursor="hand2",
    command=restart_with_delay
)
restart_delay_button.pack(pady=20, ipadx=10, ipady=5)

# Log-out button
logout_button = tk.Button(
    root,
    text="Log Out",
    font=("Arial", 20, "bold"),
    bg="#e74c3c",  # A nice red color
    fg="white",
    relief=tk.RAISED,
    cursor="hand2",
    command=log_out_system
)
logout_button.pack(pady=20, ipadx=10, ipady=5)

# Shutdown button
shutdown_button = tk.Button(
    root,
    text="Shut Down",
    font=("Arial", 20, "bold"),
    bg="#9b59b6",  # A nice purple color
    fg="white",
    relief=tk.RAISED,
    cursor="hand2",
    command=shutdown_system
)
shutdown_button.pack(pady=20, ipadx=10, ipady=5)

# Start the main event loop to display the window.
root.mainloop()
