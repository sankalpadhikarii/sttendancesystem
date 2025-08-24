from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
from student import Student
import os
from train import Train
from face_recognition import Face_Recognition
from attendence import Attendance
import login  # Import login.py for redirection

class Face_Recognition_System:
    def __init__(self, root, logged_in=False):
        if not logged_in:
            raise PermissionError("Access denied: Please log in first")
        
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        # Background
        try:
            bg_img = Image.open("/media/e/finalProject/attendence system/images/bg.jpg")
            bg_img = bg_img.resize((1530, 790), Image.LANCZOS)
            self.photoimg = ImageTk.PhotoImage(bg_img)
            f_lbl = Label(self.root, image=self.photoimg)
            f_lbl.place(x=0, y=0, width=1530, height=790)
        except Exception as e:
            print(f"[WARNING] Could not load background image: {e}")
            self.root.configure(bg="#f0f4f8")

        # Title
        title_lbl = Label(
            self.root,
            text="Automatic Attendance System",
            font=("Segoe UI", 35, "bold"),
            bg="#2c3e50",
            fg="white",
            pady=10
        )
        title_lbl.place(x=0, y=0, width=1530, height=60)

        # Line
        line_canvas = Canvas(self.root, bg="#2c3e50", highlightthickness=0)
        line_canvas.place(x=0, y=60, width=1530, height=5)
        line_canvas.create_line(0, 2, 1530, 2, fill="white", width=3)

        # Button Frame
        btn_frame = Frame(self.root, bg="white", bd=2, relief=RIDGE)
        btn_frame.place(x=150, y=100, width=1170, height=580)

        # First Row: Student Details, Face Detection, Attendance
        # Student Details Button
        img1 = Image.open("/media/e/finalProject/attendence system/images/student.png")
        img1 = img1.resize((200, 150), Image.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)
        b1 = Button(
            btn_frame,
            image=self.photoimg1,
            command=self.student_details,
            cursor="hand2",
            bd=0,
            bg="white",
            activebackground="white"
        )
        b1.place(x=50, y=50, width=200, height=150)
        b2 = Button(
            btn_frame,
            text="Student Details",
            command=self.student_details,
            cursor="hand2",
            font=("Segoe UI", 14, "bold"),
            bg="#3498db",
            fg="white",
            activebackground="#2980b9",
            activeforeground="white",
            bd=0,
            relief=FLAT
        )
        b2.place(x=50, y=210, width=200, height=40)

        # Face Detection Button
        img2 = Image.open("/media/e/finalProject/attendence system/images/face_d.png")
        img2 = img2.resize((200, 150), Image.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)
        b3 = Button(
            btn_frame,
            image=self.photoimg2,
            command=self.face_recognition,
            cursor="hand2",
            bd=0,
            bg="white",
            activebackground="white"
        )
        b3.place(x=385, y=50, width=200, height=150)
        b4 = Button(
            btn_frame,
            text="Face Detection",
            command=self.face_recognition,
            cursor="hand2",
            font=("Segoe UI", 14, "bold"),
            bg="#3498db",
            fg="white",
            activebackground="#2980b9",
            activeforeground="white",
            bd=0,
            relief=FLAT
        )
        b4.place(x=385, y=210, width=200, height=40)

        # Attendance Button
        img3 = Image.open("/media/e/finalProject/attendence system/images/att.png")
        img3 = img3.resize((200, 150), Image.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)
        b5 = Button(
            btn_frame,
            image=self.photoimg3,
            command=self.attendance_data,
            cursor="hand2",
            bd=0,
            bg="white",
            activebackground="white"
        )
        b5.place(x=720, y=50, width=200, height=150)
        b6 = Button(
            btn_frame,
            text="Attendance",
            command=self.attendance_data,
            cursor="hand2",
            font=("Segoe UI", 14, "bold"),
            bg="#3498db",
            fg="white",
            activebackground="#2980b9",
            activeforeground="white",
            bd=0,
            relief=FLAT
        )
        b6.place(x=720, y=210, width=200, height=40)

        # Second Row: Train Faces, Photos
        # Train Faces Button
        img4 = Image.open("/media/e/finalProject/attendence system/images/ml.png")
        img4 = img4.resize((200, 150), Image.LANCZOS)
        self.photoimg4 = ImageTk.PhotoImage(img4)
        b7 = Button(
            btn_frame,
            image=self.photoimg4,
            command=self.train_data,
            cursor="hand2",
            bd=0,
            bg="white",
            activebackground="white"
        )
        b7.place(x=217, y=290, width=200, height=150)
        b8 = Button(
            btn_frame,
            text="Train Faces",
            command=self.train_data,
            cursor="hand2",
            font=("Segoe UI", 14, "bold"),
            bg="#3498db",
            fg="white",
            activebackground="#2980b9",
            activeforeground="white",
            bd=0,
            relief=FLAT
        )
        b8.place(x=217, y=450, width=200, height=40)

        # Photos Button
        img5 = Image.open("/media/e/finalProject/attendence system/images/photos.png")
        img5 = img5.resize((200, 150), Image.LANCZOS)
        self.photoimg5 = ImageTk.PhotoImage(img5)
        b9 = Button(
            btn_frame,
            image=self.photoimg5,
            command=self.photos,
            cursor="hand2",
            bd=0,
            bg="white",
            activebackground="white"
        )
        b9.place(x=552, y=290, width=200, height=150)
        b10 = Button(
            btn_frame,
            text="Photos",
            command=self.photos,
            cursor="hand2",
            font=("Segoe UI", 14, "bold"),
            bg="#3498db",
            fg="white",
            activebackground="#2980b9",
            activeforeground="white",
            bd=0,
            relief=FLAT
        )
        b10.place(x=552, y=450, width=200, height=40)

        # Logout Button
        img6 = Image.open("/media/e/finalProject/attendence system/images/logout.png")
        img6 = img6.resize((30, 30), Image.LANCZOS)
        self.photoimg6 = ImageTk.PhotoImage(img6)
        b11 = Button(
            self.root,
            command=self.Lout,
            image=self.photoimg6,
            cursor="hand2",
            bd=0,
            bg="#2c3e50",
            activebackground="#2c3e50"
        )
        b11.place(x=1450, y=10, width=50, height=50)
        b12 = Button(
            self.root,
            command=self.Lout,
            text="Log Out",
            cursor="hand2",
            font=("Segoe UI", 14, "bold"),
            bg="#e74c3c",
            fg="white",
            activebackground="#c0392b",
            activeforeground="white",
            bd=0,
            relief=FLAT
        )
        b12.place(x=1350, y=10, width=100, height=50)

    def Lout(self):
        if messagebox.askyesno("Face Recognition", "Do you want to log out?", parent=self.root):
            self.root.destroy()
            # Launch login.py
            root = Tk()
            app = login.LoginSignupApp(root)
            root.mainloop()
        else:
            return

    def student_details(self):
        self.new_window = Toplevel(self.root)
        self.app = Student(self.new_window)

    def train_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Train(self.new_window)

    def face_recognition(self):
        self.new_window = Toplevel(self.root)
        self.app = Face_Recognition(self.new_window)

    def attendance_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Attendance(self.new_window)

    def photos(self):
        # Placeholder for Photos functionality
        self.new_window = Toplevel(self.root)
        self.new_window.geometry("1530x790+0+0")
        self.new_window.title("Photos")
        Label(self.new_window, text="Photos Gallery (To be implemented)", font=("Segoe UI", 30, "bold")).pack(pady=20)

if __name__ == "__main__":
    print("Please run login.py to access the application")
    # root = Tk()
    # obj = Face_Recognition_System(root)
    # root.mainloop()