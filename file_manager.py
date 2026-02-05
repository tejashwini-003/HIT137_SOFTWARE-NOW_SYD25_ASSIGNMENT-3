from tkinter import filedialog, messagebox
import cv2

class FileManager:
    def open_image(self):
        filetypes = [("Image files", "*.jpg *.png *.bmp")]
        path = filedialog.askopenfilename(filetypes=filetypes)
        if path:
            img = cv2.imread(path)
            if img is None:
                messagebox.showerror("Error", "Failed to load image")
                return None, None
            return img, path
        return None, None

    def save_image(self, img, path=None):
        if path is None:
            path = filedialog.asksaveasfilename(
                defaultextension=".jpg",
                filetypes=[("JPEG", "*.jpg"), ("PNG", "*.png"), ("BMP", "*.bmp")]
            )
            if not path:
                return None
        success = cv2.imwrite(path, img)
        if not success:
            messagebox.showerror("Error", "Failed to save image")
        return path
