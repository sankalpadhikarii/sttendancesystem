from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import os
import cv2
import numpy as np

class Train:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")
        
        # Start training automatically
        self.train_classifier()

    def train_classifier(self):
        # Create loading window
        loading_window = Toplevel(self.root)
        loading_window.title("Processing")
        loading_window.geometry("300x100+600+300")
        loading_window.transient(self.root)  # Tie to main window
        loading_window.grab_set()  # Make modal

        Label(loading_window, text="Training... Please wait", font=("Segoe UI", 12)).pack(pady=10)
        progress = ttk.Progressbar(loading_window, mode="indeterminate", length=200)
        progress.pack(pady=10)
        progress.start(10)  # Start indeterminate animation

        data_dir = "data"
        if not os.path.exists(data_dir):
            loading_window.destroy()
            messagebox.showerror("Error", "Renamed data directory not found!")
            return

        path = [os.path.join(data_dir, file) for file in os.listdir(data_dir) if file.lower().endswith(('.jpg'))]
        faces = []
        ids = []

        for image_path in path:
            try:
                img = Image.open(image_path).convert('L').resize((550, 550))
                imageNp = np.array(img, 'uint8')
                filename = os.path.basename(image_path)
                id_str = filename.split('.')[1]  # Expected: user.<id>.<count>.jpg
                student_id = int(id_str)
                faces.append(imageNp)
                ids.append(student_id)
                print(f"Loaded: {filename} with ID: {student_id}")
                self.root.update()
            except Exception as e:
                print(f"Skipping {image_path}: {e}")
                continue

        if not faces:
            loading_window.destroy()
            messagebox.showerror("Error", "No valid images found for training!")
            return

        ids = np.array(ids)

        try:
            classifier = cv2.face.LBPHFaceRecognizer_create()
            classifier.train(faces, ids)
            classifier.write("lbphc.xml")
            loading_window.destroy()
            messagebox.showinfo("Result", "✅ Training Completed!")
        except Exception as e:
            loading_window.destroy()
            messagebox.showerror("Error", f"Training failed: {str(e)}")

if __name__ == "__main__":
    root = Tk()
    obj = Train(root)
    root.mainloop()