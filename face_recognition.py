from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import os
from time import strftime
from datetime import datetime
import cv2
import numpy as np
import mysql.connector
from tkinter import messagebox

class Face_Recognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        # Variables
        self.status_var = StringVar()
        self.status_var.set("Status: Idle")
        self.video_cap = None
        self.is_running = False
        self.session_csv = None
        self.student_cache = {}  # Cache for student data
        self.marked_ids = set()  # Track marked IDs in session

        # Background
        try:
            bg_img = Image.open("images/bg.jpg")
            bg_img = bg_img.resize((1530, 790), Image.LANCZOS)
            self.photoimg_bg = ImageTk.PhotoImage(bg_img)
            bg_label = Label(self.root, image=self.photoimg_bg)
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except Exception as e:
            print(f"[WARNING] Could not load background image: {e}")
            self.root.configure(bg="#f0f4f8")

        # Title
        title_lbl = Label(
            self.root,
            text="Face Recognition",
            font=("Segoe UI", 30, "bold"),
            bg="#2c3e50",
            fg="white",
            pady=10
        )
        title_lbl.place(x=0, y=0, width=1530, height=60)

        # Video Feed Frame
        video_frame = Frame(self.root, bg="white", bd=2, relief=RIDGE)
        video_frame.place(x=150, y=100, width=1170, height=580)

        # Video Feed Label
        self.video_label = Label(video_frame, bg="#000000")
        self.video_label.place(x=0, y=0, width=1166, height=576)

        # Status Label
        status_label = Label(
            self.root,
            textvariable=self.status_var,
            font=("Segoe UI", 14),
            bg="#f0f4f8",
            fg="#2c3e50"
        )
        status_label.place(x=150, y=680, width=1170)

        # Buttons
        btn_frame = Frame(self.root, bg="white", bd=2, relief=RIDGE)
        btn_frame.place(x=150, y=700, width=1170, height=50)

        start_btn = Button(
            btn_frame,
            text="Start Recognition",
            command=self.start_face_recognition,
            font=("Segoe UI", 12, "bold"),
            bg="#3498db",
            fg="white",
            activebackground="#2980b9",
            width=15,
            cursor="hand2"
        )
        start_btn.pack(side=LEFT, padx=10, pady=5)

        stop_btn = Button(
            btn_frame,
            text="Stop Recognition",
            command=self.stop_face_recognition,
            font=("Segoe UI", 12, "bold"),
            bg="#e74c3c",
            fg="white",
            activebackground="#c0392b",
            width=15,
            cursor="hand2"
        )
        stop_btn.pack(side=LEFT, padx=10, pady=5)

        # Initialize face cascade
        cascade_path = "haarcascade_frontalface_alt.xml"
        if not os.path.exists(cascade_path):
            messagebox.showerror("Error", f"Haar cascade file '{cascade_path}' not found!", parent=self.root)
            self.root.destroy()
            return
        self.face_cascade = cv2.CascadeClassifier(cascade_path)
        if self.face_cascade.empty():
            messagebox.showerror("Error", "Failed to load Haar cascade classifier!", parent=self.root)
            self.root.destroy()
            return

        # Initialize face recognizer
        self.clf = None
        model_path = "lbphc.xml"
        try:
            if not hasattr(cv2, 'face') or not hasattr(cv2.face, 'LBPHFaceRecognizer_create'):
                raise AttributeError("OpenCV face recognition module not found. Please install opencv-contrib-python.")
            if not os.path.exists(model_path):
                raise FileNotFoundError(f"Trained model '{model_path}' not found. Please train the model first.")
            self.clf = cv2.face.LBPHFaceRecognizer_create()
            self.clf.read(model_path)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load face recognizer model: {e}", parent=self.root)
            self.root.destroy()
            return

        # Load student data into cache
        self.load_student_cache()

    def load_student_cache(self):
        try:
            conn = mysql.connector.connect(
                host="localhost",
                username="root",
                password="",  # Update with secure password
                database="FaceRecognition"
            )
            cursor = conn.cursor()
            cursor.execute("SELECT std_id, std_name, roll, dep FROM student")
            for row in cursor.fetchall():
                self.student_cache[str(row[0])] = {"name": row[1], "roll": row[2], "dep": row[3]}
            conn.close()
            print(f"[INFO] Loaded {len(self.student_cache)} students into cache")
        except mysql.connector.Error as e:
            messagebox.showerror("Error", f"Failed to load student data: {e}", parent=self.root)

    def mark_attendance(self, std_id, roll, name, dep):
        if not self.session_csv:
            print("[ERROR] No session CSV file defined")
            self.status_var.set("Error: No session CSV file")
            return

        now = datetime.now()
        date_str = now.strftime("%Y-%m-%d")
        time_str = now.strftime("%H:%M:%S")
        csv_file = self.session_csv
        std_id = str(std_id)  # Convert to string

        try:
            # Check if student has already been marked
            if std_id in self.marked_ids:
                print(f"[INFO] {name} already marked")
                self.status_var.set(f"Status: {name} already marked")
                return

            # Append new attendance record
            with open(csv_file, "a", newline="\n") as f:
                f.write(f"{std_id},{roll},{name},{dep},{date_str},{time_str},Present\n")
                self.marked_ids.add(std_id)  # Track marked ID
                print(f"[INFO] Attendance marked for {name}")
                self.status_var.set(f"Status: Attendance marked for {name}")

        except Exception as e:
            print(f"[ERROR] Failed to mark attendance: {e}")
            self.status_var.set(f"Error: Failed to mark attendance: {e}")

    def draw_boundary(self, img, classifier, scaleFactor, minNeighbors, color, text, clf):
        gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)
        coordinates = []

        for (x, y, w, h) in features:
            cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 3)
            id, predict = clf.predict(gray_image[y:y+h, x:x+w])
            confidence = int((100 * (1 - predict / 300)))
            std_id = str(id)  # Convert to string

            if confidence > 75 and std_id in self.student_cache:
                student = self.student_cache[std_id]
                name, roll, dep = student["name"], student["roll"], student["dep"]
                cv2.putText(img, f"Name: {name}", (x, y-55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                cv2.putText(img, f"Roll: {roll}", (x, y-30), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                cv2.putText(img, f"Dep: {dep}", (x, y-5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                self.mark_attendance(std_id, roll, name, dep)
            else:
                cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 3)
                cv2.putText(img, "Unknown Face", (x, y-5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)

            coordinates.append((x, y, w, h))

        return img, coordinates

    def start_face_recognition(self):
        if self.is_running:
            return
        if self.clf is None:
            messagebox.showerror("Error", "Face recognizer not initialized!", parent=self.root)
            return

        # Create attendance directory
        if not os.path.exists("attendance"):
            os.makedirs("attendance")

        # Initialize CSV file
        now = datetime.now()
        csv_filename = f"attendance/attendance_{now.strftime('%Y%m%d_%H%M%S')}.csv"
        self.session_csv = csv_filename
        try:
            with open(csv_filename, "w", newline="\n") as f:
                f.write("StudentID,RollNo,Name,Department,Date,Time,Status\n")
            self.marked_ids.clear()  # Reset marked IDs for new session
        except Exception as e:
            print(f"[ERROR] Failed to create CSV file: {e}")
            self.status_var.set(f"Error: Failed to create CSV file: {e}")
            return

        # Start video capture
        self.video_cap = cv2.VideoCapture(0)
        if not self.video_cap.isOpened():
            messagebox.showerror("Error", "Failed to open webcam!", parent=self.root)
            return

        self.is_running = True
        self.status_var.set("Status: Face recognition running")
        self.update_video()

    def update_video(self):
        if not self.is_running:
            return

        ret, frame = self.video_cap.read()
        if ret:
            frame, _ = self.draw_boundary(
                frame,
                self.face_cascade,
                1.1,
                5,
                (255, 255, 255),
                "Face",
                self.clf
            )
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame_rgb)
            img = img.resize((1166, 576), Image.LANCZOS)
            self.photoimg_video = ImageTk.PhotoImage(img)
            self.video_label.configure(image=self.photoimg_video)
            self.video_label.image = self.photoimg_video

        self.root.after(10, self.update_video)

    def stop_face_recognition(self):
        if self.is_running:
            self.is_running = False
            if self.video_cap:
                self.video_cap.release()
                self.video_cap = None
            self.session_csv = None
            self.marked_ids.clear()
            self.status_var.set("Status: Face recognition stopped")
            self.video_label.configure(image="")

if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()