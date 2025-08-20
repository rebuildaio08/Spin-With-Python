# This program generates a QR code from user input and saves it as a PNG file.
# It uses the `qrcode` library for generation and `tkinter` for the graphical user interface (GUI).

# To run this script, you need to install the required libraries first:
# pip install qrcode
# pip install Pillow (Pillow is a dependency of qrcode for image saving)

import tkinter as tk
from tkinter import messagebox
import qrcode
from PIL import Image

def generate_qr_code():
    """
    Generates a QR code based on the data and filename entered by the user.
    """
    # Get the data and filename from the GUI entry fields.
    data = data_entry.get()
    filename = filename_entry.get()

    # Validate the user input.
    if not data:
        status_label.config(text="Status: Please enter some data to encode.", fg="red")
        return
    if not filename:
        status_label.config(text="Status: Please enter a filename.", fg="red")
        return

    # Add '.png' extension if the user didn't include it.
    if not filename.endswith(".png"):
        filename += ".png"

    try:
        # Create a QR code object.
        # version: Controls the size of the QR code (1 to 40).
        # error_correction: How much redundancy is in the code.
        # box_size: The number of pixels for each box of the QR code.
        # border: The thickness of the border around the QR code.
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=4,
        )

        # Add the data to the QR code object.
        qr.add_data(data)
        qr.make(fit=True)

        # Create the QR code image.
        # You can customize the colors here. The user's original code
        # showed how to change fill and back colors.
        img = qr.make_image(fill_color="black", back_color="white")

        # Save the image file.
        img.save(filename)
        status_label.config(text=f"Status: QR Code saved as '{filename}'!", fg="green")

    except Exception as e:
        status_label.config(text=f"Status: An error occurred: {e}", fg="red")
        messagebox.showerror("Error", f"An error occurred: {e}")

# --- GUI Setup ---
if __name__ == "__main__":
    # Create the main application window.
    root = tk.Tk()
    root.title("QR Code Generator")
    root.geometry("400x300")
    root.resizable(False, False)
    root.config(bg="#f0f0f0")

    # Frame to hold the input widgets.
    frame = tk.Frame(root, bg="#f0f0f0", padx=20, pady=20)
    frame.pack(pady=20)

    # Label and entry for the data to encode.
    data_label = tk.Label(frame, text="Enter Data:", bg="#f0f0f0", font=("Arial", 12))
    data_label.grid(row=0, column=0, sticky="w", pady=5)
    data_entry = tk.Entry(frame, width=40, font=("Arial", 12))
    data_entry.grid(row=1, column=0, pady=5)

    # Label and entry for the filename.
    filename_label = tk.Label(frame, text="Save As (e.g., 'my_qr_code.png'):", bg="#f0f0f0", font=("Arial", 12))
    filename_label.grid(row=2, column=0, sticky="w", pady=5)
    filename_entry = tk.Entry(frame, width=40, font=("Arial", 12))
    filename_entry.grid(row=3, column=0, pady=5)

    # Button to trigger the QR code generation.
    generate_button = tk.Button(root, text="Generate QR Code", command=generate_qr_code, bg="#4CAF50", fg="white", font=("Arial", 14, "bold"), relief="raised", bd=3)
    generate_button.pack(pady=10)

    # Label to display the status of the operation.
    status_label = tk.Label(root, text="Status: Ready", bg="#f0f0f0", font=("Arial", 10))
    status_label.pack(pady=5)

    # Start the Tkinter event loop.
    root.mainloop()
