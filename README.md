# Image Editor Application

## Description
This is a comprehensive image editing application developed in Python as part of HIT137 Assignment 3. The application provides a user-friendly graphical interface for loading, editing, and saving images. It leverages OpenCV for image processing operations and Tkinter for the GUI, allowing users to apply various filters, adjustments, and geometric transformations in real-time. The editor supports undo/redo functionality to facilitate experimentation and includes features like reset to revert all changes.

The project demonstrates object-oriented programming principles, modular design, and integration of third-party libraries for image manipulation. It is designed to be simple yet functional, suitable for basic image editing tasks.

## Features
The application includes the following key features:

### File Operations
- **Open Image**: Load images in JPG, PNG, or BMP formats using a file dialog.
- **Save Image**: Save the edited image to a specified location with the same or different format.
- **Save As**: Choose a new file name and location for saving.

### Filters and Adjustments
- **Grayscale**: Convert the image to black and white.
- **Edge Detection**: Apply Canny edge detection to highlight edges in the image.
- **Blur**: Adjust Gaussian blur with a slider (kernel size from 1 to 25, ensuring odd values).
- **Brightness**: Increase or decrease brightness (-100 to +100 range).
- **Contrast**: Adjust contrast (0.5 to 3.0 multiplier).

### Geometric Transformations
- **Rotate**: Rotate the image by 90°, 180°, or 270° clockwise.
- **Flip**: Flip horizontally or vertically.
- **Resize**: Scale the image from 20% to 200% of original size.

### Editing Tools
- **Undo/Redo**: Revert or reapply changes using stacks to store image states.
- **Reset All**: Revert to the original image and reset all controls.

### User Interface
- **Menu Bar**: File menu for open/save operations, Edit menu for undo/redo.
- **Control Panel**: Sliders and buttons for adjustments, placed on the right side.
- **Image Display**: Canvas that resizes the image to fit the window while maintaining aspect ratio.
- **Status Bar**: Displays the current image filename and dimensions.

## Requirements
To run this application, ensure the following are installed:

- **Python**: Version 3.6 or higher (tested on 3.8+). Download from [python.org](https://www.python.org/).
- **Tkinter**: Usually included with Python installations. If missing, install via package manager (e.g., `sudo apt-get install python3-tk` on Ubuntu).
- **OpenCV**: Version 4.0 or higher. Install via pip: `opencv-python`.
- **Pillow (PIL)**: Version 8.0 or higher. Install via pip: `pillow`.

### Checking Versions
Run the following commands in a terminal to verify installations:
```bash
python --version
python -c "import tkinter; print('Tkinter available')"
python -c "import cv2; print('OpenCV version:', cv2.__version__)"
python -c "import PIL; print('Pillow version:', PIL.__version__)"
```

## Installation
Follow these steps to set up the application:

1. **Clone or Download the Repository**:
   - If using Git: `git clone <repository-url>`
   - Or download the ZIP and extract to a folder.

2. **Navigate to the Project Directory**:
   ```bash
   cd "Assignment 3"
   ```

3. **Install Python Dependencies**:
   ```bash
   pip install opencv-python pillow
   ```
   - If using a virtual environment, activate it first: `python -m venv venv` then `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Linux/Mac).

4. **Verify Installation**:
   - Run `python main.py` to launch the application. If it opens without errors, installation is successful.

### Troubleshooting
- If `pip` is not recognized, ensure Python is added to PATH.
- For permission errors, use `pip install --user` or run as administrator.
- On Linux, if Tkinter is missing, install `python3-tk`.

## Usage
1. **Launch the Application**:
   ```bash
   python main.py
   ```
   This opens the main window with a black canvas and control panel.

2. **Open an Image**:
   - Go to File > Open, or use the open button if available.
   - Select an image file (JPG, PNG, BMP).

3. **Apply Edits**:
   - Use the control panel sliders and buttons to adjust blur, brightness, contrast, rotation, flip, and resize.
   - Toggle filters like Grayscale or Edge Detection.
   - The image updates in real-time.

4. **Undo/Redo**:
   - Use Edit > Undo/Redo or buttons to navigate changes.

5. **Save the Image**:
   - File > Save to overwrite, or Save As for a new file.

6. **Reset**:
   - Click "Reset All" to revert to the original image.

### Example Workflow
- Open a photo.
- Apply 50% blur and increase brightness by 20.
- Rotate 90° and flip horizontally.
- Save as a new file.


## Screenshots
Example screenshots from the application are provided in the `screenshots/` folder. 

- `1_main_interface.png` — Main application window with the image centered and the right-side control panel visible (default view).
- `2_image.png` — Original image 
- `3_flip_vertical.png` — Image flipped vertically
- `4_flip_horizontal.png` — Image flipped horizontally
- `5_resize_2.png` — Zoomed or larger image view after increasing the resize/scale.
- `6_edge_detection.png` — Edge Detection filter applied (Canny output displayed as white edges on black background).
- `7 brightness.png` — Image's brightness can be adjusted 
- `8 contrast.png` — Image's contrast can be adjusted 
- `9 blurness.png` — Image's blurness can be adjusted 
- `10_rotated_90.png` — Image rotated 90° clockwise.
- `11_rotated_180.png` — Image rotated 180° (upside-down view).
- `12_rotated_270.png` — Image rotated 270°.
- `13_grayscale.png` — Grayscale filter applied (image shown in gray tones).
- `14_resize_1.png` — Image scaled down to be a small thumbnail on the canvas.
- `15_large_scale.png` — Image scaled up to fill more of the canvas.
- `16_error_dialog.png` — Error dialog shown when attempting to save/save as without uploading an image.

Example markdown to embed a screenshot in the README:

```
![Main view](screenshots/1_main_view.png)
```


## Code Structure
The application is modular, with each file handling a specific responsibility:

- **main.py**:
  - Entry point of the application.
  - Imports and initializes `ImageProcessor`, `FileManager`, and `ImageEditorGUI`.
  - Calls `root.mainloop()` to start the Tkinter event loop.
  - Key function: `main()` – sets up the app and runs it.

- **gui_app.py**:
  - Defines `ImageEditorGUI` class, inheriting from no base class but using Tkinter widgets.
  - Methods:
    - `__init__`: Sets up the root window, menus, layout, and status bar.
    - `create_menu`, `create_layout`, `create_status_bar`: Build UI components.
    - `update_image`: Applies transformations in sequence and updates display.
    - `display_image`: Converts BGR to RGB, resizes for canvas, and shows using PIL.
    - Event handlers like `open_image`, `save_image`, `toggle_grayscale`, etc.
  - Manages state variables for filters and adjustments.

- **image_processor.py**:
  - Defines `ImageProcessor` class for image manipulations.
  - Attributes: `original_image`, `current_image`, `undo_stack`, `redo_stack`.
  - Methods:
    - `set_image`: Initializes images and clears stacks.
    - `push_state`: Saves current state for undo.
    - `undo`/`redo`: Restores previous/next states.
    - Filter methods: `apply_grayscale`, `apply_edge`, `apply_blur`, `apply_brightness`, `apply_contrast`.
    - Geometric methods: `rotate`, `flip`, `resize`.
  - Uses NumPy for array operations and OpenCV for processing.

- **file_manager.py**:
  - Defines `FileManager` class for I/O operations.
  - Methods:
    - `open_image`: Uses `filedialog.askopenfilename` and `cv2.imread`.
    - `save_image`: Uses `filedialog.asksaveasfilename` and `cv2.imwrite`.
  - Handles errors like failed loads/saves with message boxes.

## Team Collaboration
All four team members communicated regularly through Microsoft Teams to plan, coordinate, and review project tasks. Work was divided based on individual strengths and availability. The technical development of the project — including Python implementation, GitHub repository management, and generation of outputs — was undertaken by one team member to ensure consistency and timely completion; other team members contributed through idea discussions, feedback, review of project components, and coordination of documentation requirements. This collaborative approach ensured that project objectives were met within the given timeframe.

## Acknowledgments
- OpenCV community for image processing libraries.
- Tkinter and Pillow for GUI and image handling.
- Developed as part of HIT137 coursework.