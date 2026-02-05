import cv2
import numpy as np

class ImageProcessor:
    def __init__(self):
        self.original_image = None
        self.current_image = None
        self.undo_stack = []
        self.redo_stack = []

    def set_image(self, img):
        self.original_image = img.copy()
        self.current_image = img.copy()
        self.undo_stack.clear()
        self.redo_stack.clear()

    def push_state(self):
        if self.current_image is not None:
            self.undo_stack.append(self.current_image.copy())
            self.redo_stack.clear()

    def undo(self):
        if self.undo_stack:
            self.redo_stack.append(self.current_image.copy())
            self.current_image = self.undo_stack.pop()

    def redo(self):
        if self.redo_stack:
            self.undo_stack.append(self.current_image.copy())
            self.current_image = self.redo_stack.pop()

    # ---------- Filters ----------
    def apply_grayscale(self, img):
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        return cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)

    def apply_edge(self, img):
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 100, 200)
        return cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)

    def apply_blur(self, img, k):
        k = max(1, int(k))
        if k % 2 == 0:
            k += 1
        return cv2.GaussianBlur(img, (k, k), 0)

    def apply_brightness(self, img, val):
        img = img.astype(np.int16) + val
        return np.clip(img, 0, 255).astype(np.uint8)

    def apply_contrast(self, img, alpha):
        img = img.astype(np.float32) * alpha
        return np.clip(img, 0, 255).astype(np.uint8)

    # ---------- Geometry ----------
    def rotate(self, img, angle):
        if angle == 90:
            return cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
        if angle == 180:
            return cv2.rotate(img, cv2.ROTATE_180)
        if angle == 270:
            return cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)
        return img

    def flip(self, img, horizontal=False, vertical=False):
        if horizontal:
            img = cv2.flip(img, 1)
        if vertical:
            img = cv2.flip(img, 0)
        return img

    def resize(self, img, scale):
        h, w = img.shape[:2]
        return cv2.resize(img, (int(w * scale), int(h * scale)))
