import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import cv2, os

class ImageEditorGUI:
    def __init__(self, root, processor, file_manager):
        self.root = root
        self.processor = processor
        self.file_manager = file_manager
        self.image_path = None

        # States
        self.active_filter = None
        self.blur_val = 1
        self.brightness_val = 0
        self.contrast_val = 1
        self.rotate_angle = 0
        self.flip_h = False
        self.flip_v = False
        self.resize_scale = 1.0

        self.root.title("Image Editor")
        self.root.geometry("1100x650")

        self.create_menu()
        self.create_layout()
        self.create_status_bar()

    def create_menu(self):
        menubar = tk.Menu(self.root)

        file_menu = tk.Menu(menubar, tearoff=0)
        edit_menu = tk.Menu(menubar, tearoff=0)

        file_menu.add_command(label="Open", command=self.open_image)
        file_menu.add_command(label="Save", command=self.save_image)
        file_menu.add_command(label="Save As", command=self.save_as)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)

        edit_menu.add_command(label="Undo", command=self.undo)
        edit_menu.add_command(label="Redo", command=self.redo)

        menubar.add_cascade(label="File", menu=file_menu)
        menubar.add_cascade(label="Edit", menu=edit_menu)
        self.root.config(menu=menubar)

    def create_layout(self):
        main = tk.Frame(self.root)
        main.pack(fill=tk.BOTH, expand=True)

        # Image canvas / label
        self.image_label = tk.Label(main, bg="black")
        self.image_label.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Control panel
        panel = tk.Frame(main, width=260)
        panel.pack(side=tk.RIGHT, fill=tk.Y)

        # Filters
        ttk.Button(panel, text="Grayscale", command=self.toggle_grayscale).pack(pady=4)
        ttk.Button(panel, text="Edge Detection", command=self.toggle_edge).pack(pady=4)

        # Blur
        ttk.Label(panel, text="Blur").pack()
        self.blur = ttk.Scale(panel, from_=1, to=25, command=self.set_blur)
        self.blur.set(1)
        self.blur.pack(fill=tk.X, padx=10)

        # Brightness
        ttk.Label(panel, text="Brightness").pack()
        self.brightness = ttk.Scale(panel, from_=-100, to=100, command=self.set_brightness)
        self.brightness.set(0)
        self.brightness.pack(fill=tk.X, padx=10)

        # Contrast
        ttk.Label(panel, text="Contrast").pack()
        self.contrast = ttk.Scale(panel, from_=0.5, to=3, command=self.set_contrast)
        self.contrast.set(1)
        self.contrast.pack(fill=tk.X, padx=10)

        # Rotation buttons
        ttk.Button(panel, text="Rotate 90°", command=lambda: self.rotate(90)).pack(pady=3)
        ttk.Button(panel, text="Rotate 180°", command=lambda: self.rotate(180)).pack(pady=3)
        ttk.Button(panel, text="Rotate 270°", command=lambda: self.rotate(270)).pack(pady=3)

        # Flip buttons
        ttk.Button(panel, text="Flip Horizontal", command=self.toggle_flip_h).pack(pady=3)
        ttk.Button(panel, text="Flip Vertical", command=self.toggle_flip_v).pack(pady=3)

        # Resize / Scale
        ttk.Label(panel, text="Resize / Scale").pack()
        self.resize = ttk.Scale(panel, from_=0.2, to=2.0, command=self.set_resize)
        self.resize.set(1.0)
        self.resize.pack(fill=tk.X, padx=10)

        # Separator and Reset
        ttk.Separator(panel).pack(fill=tk.X, pady=10)
        ttk.Button(panel, text="Reset All", command=self.reset_all).pack(pady=6)

    # ---------- STATUS BAR ----------
    def create_status_bar(self):
        self.status = tk.Label(self.root, anchor=tk.W)
        self.status.pack(side=tk.BOTTOM, fill=tk.X)

    # ---------- CORE ----------
    def update_image(self):
        if self.processor.original_image is None:
            return

        self.processor.push_state()
        img = self.processor.original_image.copy()

        img = self.processor.resize(img, self.resize_scale)
        img = self.processor.flip(img, self.flip_h, self.flip_v)
        if self.rotate_angle:
            img = self.processor.rotate(img, self.rotate_angle)

        img = self.processor.apply_blur(img, self.blur_val)
        img = self.processor.apply_brightness(img, self.brightness_val)
        img = self.processor.apply_contrast(img, self.contrast_val)

        if self.active_filter == "grayscale":
            img = self.processor.apply_grayscale(img)
        elif self.active_filter == "edge":
            img = self.processor.apply_edge(img)

        self.processor.current_image = img
        self.display_image()

    def display_image(self):
        if self.processor.current_image is None:
            return

        img = cv2.cvtColor(self.processor.current_image, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(img)

        # Get canvas size (label size)
        self.image_label.update_idletasks()
        canvas_w = self.image_label.winfo_width()
        canvas_h = self.image_label.winfo_height()
        if canvas_w < 10 or canvas_h < 10:
            canvas_w, canvas_h = 760, 520  # fallback

        # Compute new image size relative to resize_scale
        w, h = img.size
        new_w = int(w * self.resize_scale)
        new_h = int(h * self.resize_scale)

        # Clamp image to canvas size
        new_w = min(new_w, canvas_w)
        new_h = min(new_h, canvas_h)

        img = img.resize((new_w, new_h), Image.LANCZOS)
        self.tk_img = ImageTk.PhotoImage(img)

        # Only update image, do not set label width/height
        self.image_label.config(image=self.tk_img)
        self.image_label.image = self.tk_img  # keep reference

        # Update status bar
        filename = os.path.basename(self.image_path) if self.image_path else "No Image"
        self.status.config(text=f"{filename} | {new_w} x {new_h}")

    # ---------- FILE ----------
    def open_image(self):
        img, path = self.file_manager.open_image()
        if img is not None:
            self.image_path = path
            self.processor.set_image(img)
            self.reset_all()

    def save_image(self):
        if self.processor.current_image is None:
            messagebox.showerror("Error", "Upload image first")
            return
        self.file_manager.save_image(self.processor.current_image, self.image_path)

    def save_as(self):
        if self.processor.current_image is None:
            messagebox.showerror("Error", "Upload image first")
            return
        self.image_path = self.file_manager.save_image(self.processor.current_image)

    # ---------- UNDO / REDO ----------
    def undo(self):
        self.processor.undo()
        self.display_image()

    def redo(self):
        self.processor.redo()
        self.display_image()

    # ---------- CONTROLS ----------
    def toggle_grayscale(self):
        self.active_filter = None if self.active_filter == "grayscale" else "grayscale"
        self.update_image()

    def toggle_edge(self):
        self.active_filter = None if self.active_filter == "edge" else "edge"
        self.update_image()

    def set_blur(self, v):
        self.blur_val = float(v)
        self.update_image()

    def set_brightness(self, v):
        self.brightness_val = int(float(v))
        self.update_image()

    def set_contrast(self, v):
        self.contrast_val = float(v)
        self.update_image()

    def rotate(self, angle):
        self.rotate_angle = (self.rotate_angle + angle) % 360
        self.update_image()

    def toggle_flip_h(self):
        self.flip_h = not self.flip_h
        self.update_image()

    def toggle_flip_v(self):
        self.flip_v = not self.flip_v
        self.update_image()

    def set_resize(self, v):
        self.resize_scale = float(v)
        self.update_image()

    # ---------- RESET ----------
    def reset_all(self):
        if self.processor.original_image is None:
            return
        self.processor.current_image = self.processor.original_image.copy()
        self.processor.undo_stack.clear()
        self.processor.redo_stack.clear()

        self.active_filter = None
        self.blur_val = 1
        self.brightness_val = 0
        self.contrast_val = 1
        self.rotate_angle = 0
        self.flip_h = False
        self.flip_v = False
        self.resize_scale = 1.0

        self.blur.set(1)
        self.brightness.set(0)
        self.contrast.set(1)
        self.resize.set(1.0)

        self.display_image()
