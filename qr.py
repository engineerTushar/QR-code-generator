import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import qrcode
from PIL import Image, ImageTk

class QRCodeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("QR Code Generator - Offline")
        self.root.geometry("450x580")
        self.root.configure(bg="#e6f2ff")
        self.qr_image = None

        # Title label
        title = tk.Label(root, text="📱 QR Code Generator", font=("Helvetica", 18, "bold"), bg="#e6f2ff", fg="#003366")
        title.pack(pady=20)

        # Input Frame
        input_frame = tk.Frame(root, bg="#e6f2ff")
        input_frame.pack(pady=10)

        tk.Label(input_frame, text="Enter Text or URL:", font=("Arial", 12), bg="#e6f2ff").pack(anchor='w')

        self.entry = ttk.Entry(input_frame, width=45, font=("Arial", 11))
        self.entry.pack(pady=8)

        # Button to generate QR
        self.generate_btn = ttk.Button(root, text="Generate QR Code", command=self.generate_qr)
        self.generate_btn.pack(pady=10)

        # QR Image Preview
        self.img_frame = tk.Frame(root, bg="#e6f2ff", relief="ridge", bd=2)
        self.img_frame.pack(pady=20)
        self.img_label = tk.Label(self.img_frame, bg="#ffffff", width=200, height=200)
        self.img_label.pack()

        # Save Button
        self.save_btn = ttk.Button(root, text="Save QR Code", command=self.save_qr)
        self.save_btn.pack(pady=10)

        # Footer
        footer = tk.Label(root, text="Developed by Tushar Kurane", font=("Arial", 10), bg="#e6f2ff", fg="#555")
        footer.pack(pady=20)

    def generate_qr(self):
        data = self.entry.get()
        if not data.strip():
            messagebox.showwarning("Input Error", "Please enter some text or a link.")
            return

        qr = qrcode.QRCode(version=1, box_size=10, border=2)
        qr.add_data(data)
        qr.make(fit=True)

        img = qr.make_image(fill_color="black", back_color="white")
        self.qr_image = img

        preview = img.resize((200, 200))
        img_tk = ImageTk.PhotoImage(preview)

        self.img_label.config(image=img_tk)
        self.img_label.image = img_tk

    def save_qr(self):
        if self.qr_image is None:
            messagebox.showerror("No QR Code", "Generate a QR Code first.")
            return

        filepath = filedialog.asksaveasfilename(defaultextension=".png",
                                                filetypes=[("PNG files", "*.png")],
                                                title="Save QR Code")
        if filepath:
            self.qr_image.save(filepath)
            messagebox.showinfo("Saved", "QR Code saved successfully!")

if __name__ == "__main__":
    root = tk.Tk()
    style = ttk.Style()
    style.theme_use('clam')
    style.configure('TButton', font=("Arial", 11), padding=6)
    app = QRCodeApp(root)
    root.mainloop()
