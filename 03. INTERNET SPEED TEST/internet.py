# This script creates a graphical user interface (GUI) for an internet speed test.
# It uses the `tkinter` library for the GUI and the `speedtest` library for the test itself.

# To run this script, you first need to install the required library:
# pip install speedtest-cli

from tkinter import Tk, Label, Button
from tkinter.ttk import Progressbar
import speedtest
import threading

# A function to run the speed test and update the GUI.
def run_speed_test():
    """
    Executes the internet speed test in a separate thread to prevent the GUI from freezing.
    """
    # Create and start a new thread to run the actual test.
    # This keeps the main application window responsive.
    test_thread = threading.Thread(target=perform_test)
    test_thread.start()

def perform_test():
    """
    Performs the download and upload speed tests and updates the labels.
    This function runs in a separate thread.
    """
    # Display "Testing..." messages while the test is in progress.
    download_label.config(text="Testing Download...")
    upload_label.config(text="Testing Upload...")
    
    # Update the window to show the new text.
    window.update_idletasks()
    
    # Initialize the speedtest object.
    st = speedtest.Speedtest()
    
    try:
        # Get the best server for the test.
        st.get_best_server()

        # Perform the download test.
        # The result is in bits per second, so we divide by 10^6 to get Mbps.
        download_speed = st.download() / (10**6)

        # Perform the upload test.
        upload_speed = st.upload() / (10**6)

        # Update the labels with the final results, rounded to 2 decimal places.
        download_label.config(text=f"{download_speed:.2f} Mbps")
        upload_label.config(text=f"{upload_speed:.2f} Mbps")

    except speedtest.SpeedtestException as e:
        # Handle exceptions if the test fails (e.g., no internet connection).
        download_label.config(text="Error")
        upload_label.config(text="Error")
        print(f"Speed test failed: {e}")
    except Exception as e:
        # Handle any other unexpected errors.
        download_label.config(text="Error")
        upload_label.config(text="Error")
        print(f"An unexpected error occurred: {e}")

# --- GUI Setup ---

# Create the main window.
window = Tk()
window.title("Internet Speed Test")
window.geometry("500x650")
window.config(bg="#1E1E2F")  # Dark blue background

# Title Label
title_label = Label(
    window,
    text="Internet Speed Test",
    font=("Helvetica", 30, "bold"),
    bg="#1E1E2F",
    fg="#E0E0F0"
)
title_label.place(x=60, y=40, height=50, width=380)

# Download Speed Section
download_text_label = Label(
    window,
    text="Download Speed",
    font=("Helvetica", 20, "bold"),
    bg="#1E1E2F",
    fg="#A0A0B0"
)
download_text_label.place(x=60, y=130, height=50, width=380)

download_label = Label(
    window,
    text="0.00 Mbps",
    font=("Helvetica", 30, "bold"),
    bg="#1E1E2F",
    fg="#66BB6A"  # Greenish color for speed
)
download_label.place(x=60, y=200, height=50, width=380)

# Upload Speed Section
upload_text_label = Label(
    window,
    text="Upload Speed",
    font=("Helvetica", 20, "bold"),
    bg="#1E1E2F",
    fg="#A0A0B0"
)
upload_text_label.place(x=60, y=290, height=50, width=380)

upload_label = Label(
    window,
    text="0.00 Mbps",
    font=("Helvetica", 30, "bold"),
    bg="#1E1E2F",
    fg="#F44336"  # Reddish color for speed
)
upload_label.place(x=60, y=360, height=50, width=380)

# Speed Check Button
check_button = Button(
    window,
    text="Check Speed",
    font=("Helvetica", 25, "bold"),
    relief="raised",
    bg="#4CAF50",  # Green button
    fg="white",
    command=run_speed_test
)
check_button.place(x=60, y=460, height=60, width=380)

# Start the application loop.
window.mainloop()
