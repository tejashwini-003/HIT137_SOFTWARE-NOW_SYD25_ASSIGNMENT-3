import tkinter as tk
from gui_app import ImageEditorGUI
from image_processor import ImageProcessor
from file_manager import FileManager

def main():
    root = tk.Tk()

    processor = ImageProcessor()
    file_manager = FileManager()

    app = ImageEditorGUI(root, processor, file_manager)

    root.mainloop()

if __name__ == "__main__":
    main()
