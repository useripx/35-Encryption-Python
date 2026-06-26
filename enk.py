import zlib
import base64
import tkinter as tk
from tkinter import messagebox

def type_writer(text_widget, text, speed=1):
    text_widget.config(state=tk.NORMAL)
    for char in text:
        text_widget.insert(tk.END, char)
        text_widget.update()
        text_widget.after(speed)
    text_widget.insert(tk.END, "\n")
    text_widget.config(state=tk.DISABLED)

def encrypt_code(input_code):
    compres_Code = zlib.compress(input_code.encode())
    encodeCodes = base64.b64encode(compres_Code).decode()
    output = f"_ = lambda __ : __import__('zlib').decompress(__import__('base64').b64decode(__[::-1]));exec((_)(b'{encodeCodes[::-1]}'))"
    return output

def on_encrypt_button_click():
    input_code = input_text.get("1.0", tk.END).strip()
    if not input_code:
        messagebox.showwarning("Warning", "Please input a valid Python code!")
        return
    
    encrypted_code = encrypt_code(input_code)
    type_writer(output_text, encrypted_code)

def clear_text():
    input_text.delete("1.0", tk.END)
    output_text.config(state=tk.NORMAL)
    output_text.delete("1.0", tk.END)
    output_text.config(state=tk.DISABLED)

# Creating the main window
root = tk.Tk()
root.title("PY Encryptor 1.0")
root.geometry("600x400")

# Bio information at the top
bio_label = tk.Label(root, text="Yogi Ario\n2313020004\nPY Encryptor 1.0", font=("Arial", 12))
bio_label.pack(pady=10)

# Input text area
input_label = tk.Label(root, text="Input Python Code:")
input_label.pack()
input_text = tk.Text(root, height=5, width=70)
input_text.pack(pady=5)

# Encrypt button
encrypt_button = tk.Button(root, text="Encrypt", command=on_encrypt_button_click)
encrypt_button.pack(pady=5)

# Output text area
output_label = tk.Label(root, text="Encrypted Code:")
output_label.pack()
output_text = tk.Text(root, height=10, width=70, state=tk.DISABLED)
output_text.pack(pady=5)

# Clear button
clear_button = tk.Button(root, text="Clear", command=clear_text)
clear_button.pack(pady=5)

# Start the GUI loop
root.mainloop()
