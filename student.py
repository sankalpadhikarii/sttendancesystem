from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os
import uuid

class Student:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        # Variables
        self.var_dep = StringVar()
        self.var_year = StringVar()
        self.var_semester = StringVar()
        self.var_std_id = StringVar()
        self.var_std_name = StringVar()
        self.var_roll = StringVar()
        self.var_gender = StringVar()
        self.var_dob = StringVar()
        self.var_email = StringVar()
        self.var_phone = StringVar()
        self.var_address = StringVar()
        self.var_radio1 = StringVar()
        self.var_search_by = StringVar()
        self.var_search_txt = StringVar()

        # Background
        try:
            bg_img = Image.open("/media/e/finalProject/attendence system/images/bg.jpg")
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
            text="Student Management",
            font=("Segoe UI", 30, "bold"),
            bg="#2c3e50",
            fg="white",
            pady=10
        )
        title_lbl.place(x=0, y=0, width=1530, height=60)

        # Left Frame
        left_frame = LabelFrame(
            self.root,
            bd=2,
            bg="white",
            relief=RIDGE,
            text="Student Details",
            font=("Segoe UI", 16, "bold"),
            fg="#2c3e50"
        )
        left_frame.place(x=20, y=80, width=740, height=690)

        # Current Course Frame
        current_course_frame = LabelFrame(
            left_frame,
            bd=2,
            bg="white",
            relief=RIDGE,
            text="Current Course Information",
            font=("Segoe UI", 14, "bold"),
            fg="#2c3e50"
        )
        current_course_frame.place(x=10, y=10, width=720, height=160)

        # Department
        dep_label = Label(current_course_frame, text="Department:", font=("Segoe UI", 12, "bold"), bg="white")
        dep_label.grid(row=1, column=1, padx=20, pady=10, sticky=W)
        dep_combo = ttk.Combobox(
            current_course_frame,
            textvariable=self.var_dep,
            font=("Segoe UI", 12),
            state="readonly",
            width=20
        )
        dep_combo["values"] = ("Select Department", "Computer", "Civil", "Mechanical")
        dep_combo.current(0)
        dep_combo.grid(row=1, column=2, padx=10, pady=10, sticky=W)

        # Year
        year_label = Label(current_course_frame, text="Year:", font=("Segoe UI", 12, "bold"), bg="white")
        year_label.grid(row=2, column=1, padx=20, pady=10, sticky=W)
        year_combo = ttk.Combobox(
            current_course_frame,
            textvariable=self.var_year,
            font=("Segoe UI", 12),
            state="readonly",
            width=20
        )
        year_combo["values"] = ("Select Year", "2020", "2021", "2022")
        year_combo.current(0)
        year_combo.grid(row=2, column=2, padx=10, pady=10, sticky=W)

        # Semester
        semester_label = Label(current_course_frame, text="Semester:", font=("Segoe UI", 12, "bold"), bg="white")
        semester_label.grid(row=3, column=1, padx=20, pady=10, sticky=W)
        semester_combo = ttk.Combobox(
            current_course_frame,
            textvariable=self.var_semester,
            font=("Segoe UI", 12),
            state="readonly",
            width=20
        )
        semester_combo["values"] = ("Select Semester", "1", "2", "3", "4", "5", "6", "7", "8")
        semester_combo.current(0)
        semester_combo.grid(row=3, column=2, padx=10, pady=10, sticky=W)

        # Class Student Frame
        class_student_frame = LabelFrame(
            left_frame,
            bd=2,
            bg="white",
            relief=RIDGE,
            text="Class Information",
            font=("Segoe UI", 14, "bold"),
            fg="#2c3e50"
        )
        class_student_frame.place(x=10, y=180, width=720, height=500)

        # Student ID
        studentId_label = Label(class_student_frame, text="Student ID:", font=("Segoe UI", 12, "bold"), bg="white")
        studentId_label.grid(row=1, column=1, padx=20, pady=10, sticky=W)
        studentId_entry = ttk.Entry(
            class_student_frame,
            textvariable=self.var_std_id,
            width=20,
            font=("Segoe UI", 12)
        )
        studentId_entry.grid(row=1, column=2, padx=10, pady=10, sticky=W)

        # Student Name
        studentName_label = Label(class_student_frame, text="Student Name:", font=("Segoe UI", 12, "bold"), bg="white")
        studentName_label.grid(row=2, column=1, padx=20, pady=10, sticky=W)
        studentName_entry = ttk.Entry(
            class_student_frame,
            textvariable=self.var_std_name,
            width=20,
            font=("Segoe UI", 12)
        )
        studentName_entry.grid(row=2, column=2, padx=10, pady=10, sticky=W)

        # Roll No
        studentRollno_label = Label(class_student_frame, text="Roll No:", font=("Segoe UI", 12, "bold"), bg="white")
        studentRollno_label.grid(row=3, column=1, padx=20, pady=10, sticky=W)
        studentRollno_entry = ttk.Entry(
            class_student_frame,
            textvariable=self.var_roll,
            width=20,
            font=("Segoe UI", 12)
        )
        studentRollno_entry.grid(row=3, column=2, padx=10, pady=10, sticky=W)

        # Date of Birth
        studentdob_label = Label(class_student_frame, text="Date of Birth:", font=("Segoe UI", 12, "bold"), bg="white")
        studentdob_label.grid(row=4, column=1, padx=20, pady=10, sticky=W)
        studentdob_entry = ttk.Entry(
            class_student_frame,
            textvariable=self.var_dob,
            width=20,
            font=("Segoe UI", 12)
        )
        studentdob_entry.grid(row=4, column=2, padx=10, pady=10, sticky=W)

        # Email
        studentemail_label = Label(class_student_frame, text="Email:", font=("Segoe UI", 12, "bold"), bg="white")
        studentemail_label.grid(row=5, column=1, padx=20, pady=10, sticky=W)
        studentemail_entry = ttk.Entry(
            class_student_frame,
            textvariable=self.var_email,
            width=20,
            font=("Segoe UI", 12)
        )
        studentemail_entry.grid(row=5, column=2, padx=10, pady=10, sticky=W)

        # Phone
        studentnumber_label = Label(class_student_frame, text="Phone:", font=("Segoe UI", 12, "bold"), bg="white")
        studentnumber_label.grid(row=6, column=1, padx=20, pady=10, sticky=W)
        studentnumber_entry = ttk.Entry(
            class_student_frame,
            textvariable=self.var_phone,
            width=20,
            font=("Segoe UI", 12)
        )
        studentnumber_entry.grid(row=6, column=2, padx=10, pady=10, sticky=W)

        # Gender
        studentGender_label = Label(class_student_frame, text="Gender:", font=("Segoe UI", 12, "bold"), bg="white")
        studentGender_label.grid(row=1, column=3, padx=20, pady=10, sticky=W)
        gen_combo = ttk.Combobox(
            class_student_frame,
            textvariable=self.var_gender,
            font=("Segoe UI", 12),
            state="readonly",
            width=20
        )
        gen_combo["values"] = ("Select Gender", "Male", "Female", "Others")
        gen_combo.current(0)
        gen_combo.grid(row=1, column=4, padx=10, pady=10, sticky=W)

        # Address
        address_label = Label(class_student_frame, text="Address:", font=("Segoe UI", 12, "bold"), bg="white")
        address_label.grid(row=2, column=3, padx=20, pady=10, sticky=W)
        address_entry = ttk.Entry(
            class_student_frame,
            textvariable=self.var_address,
            width=20,
            font=("Segoe UI", 12)
        )
        address_entry.grid(row=2, column=4, padx=10, pady=10, sticky=W)

        # Radio Buttons
        radiobtn1 = ttk.Radiobutton(class_student_frame, text="Photo Sample", variable=self.var_radio1, value="Yes")
        radiobtn1.grid(row=3, column=3, padx=20, pady=10, sticky=W)
        radiobtn2 = ttk.Radiobutton(class_student_frame, text="No Photo Sample", variable=self.var_radio1, value="No")
        radiobtn2.grid(row=3, column=4, padx=10, pady=10, sticky=W)

        # Button Frame (Camera Controls)
        btn_frame_camera = Frame(class_student_frame, bg="white", bd=2, relief=RIDGE)
        btn_frame_camera.grid(row=4, column=3, columnspan=2, padx=10, pady=5, sticky=W)
        photo_btn = Button(
            btn_frame_camera,
            text="Start Camera",
            command=self.start_camera,
            font=("Segoe UI", 12, "bold"),
            bg="#3498db",
            fg="white",
            activebackground="#2980b9",
            activeforeground="white",
            width=12,
            cursor="hand2"
        )
        photo_btn.pack(side=LEFT, padx=5, pady=5)
        stop_btn = Button(
            btn_frame_camera,
            text="Stop Camera",
            command=self.stop_camera,
            font=("Segoe UI", 12, "bold"),
            bg="#e74c3c",
            fg="white",
            activebackground="#c0392b",
            activeforeground="white",
            width=12,
            cursor="hand2",
            state=DISABLED
        )
        stop_btn.pack(side=LEFT, padx=5, pady=5)
        self.stop_button = stop_btn

        # Button Frame (Data Operations)
        btn_frame1 = Frame(class_student_frame, bg="white", bd=2, relief=RIDGE)
        btn_frame1.grid(row=5, column=3, columnspan=2, padx=10, pady=5, sticky=W)

        btn_frame2 = Frame(class_student_frame, bg="white", bd=2, relief=RIDGE)
        btn_frame2.grid(row=6, column=3, columnspan=2, padx=10, pady=5, sticky=W)
        save_btn = Button(
            btn_frame1,
            text="Save",
            command=self.add_data,
            font=("Segoe UI", 12, "bold"),
            bg="#3498db",
            fg="white",
            activebackground="#2980b9",
            activeforeground="white",
            width=10,
            cursor="hand2"
        )
        save_btn.pack(side=LEFT, padx=5, pady=5)
        del_btn = Button(
            btn_frame1,
            text="Delete",
            command=self.delete_data,
            font=("Segoe UI", 12, "bold"),
            bg="#e74c3c",
            fg="white",
            activebackground="#c0392b",
            activeforeground="white",
            width=10,
            cursor="hand2"
        )
        del_btn.pack(side=LEFT, padx=5, pady=5)
        update_btn = Button(
            btn_frame2,
            text="Update",
            command=self.update_data,
            font=("Segoe UI", 12, "bold"),
            bg="#2ecc71",
            fg="white",
            activebackground="#27ae60",
            activeforeground="white",
            width=10,
            cursor="hand2"
        )
        update_btn.pack(side=LEFT, padx=5, pady=5)
        reset_btn = Button(
            btn_frame2,
            text="Reset",
            command=self.reset_data,
            font=("Segoe UI", 12, "bold"),
            bg="#f1c40f",
            fg="white",
            activebackground="#f39c12",
            activeforeground="white",
            width=10,
            cursor="hand2"
        )
        reset_btn.pack(side=LEFT, padx=5, pady=5)

        # Right Frame
        right_frame = LabelFrame(
            self.root,
            bd=2,
            bg="white",
            relief=RIDGE,
            text="Student Data",
            font=("Segoe UI", 16, "bold"),
            fg="#2c3e50"
        )
        right_frame.place(x=780, y=80, width=730, height=690)

        # Search Frame
        search_frame = LabelFrame(
            right_frame,
            bd=2,
            bg="white",
            relief=RIDGE,
            text="Search System",
            font=("Segoe UI", 14, "bold"),
            fg="#2c3e50"
        )
        search_frame.place(x=10, y=10, width=710, height=70)
        search_label = Label(search_frame, text="Search By:", font=("Segoe UI", 12, "bold"), bg="white")
        search_label.grid(row=1, column=1, padx=10, pady=10, sticky=W)
        self.search_combo = ttk.Combobox(
            search_frame,
            textvariable=self.var_search_by,
            font=("Segoe UI", 12),
            state="readonly",
            width=12
        )
        self.search_combo["values"] = ("Select", "Roll_No", "Name", "Phone_No")
        self.search_combo.current(0)
        self.search_combo.grid(row=1, column=2, padx=5, pady=10, sticky=W)
        self.search_entry = ttk.Entry(
            search_frame,
            textvariable=self.var_search_txt,
            width=15,
            font=("Segoe UI", 12)
        )
        self.search_entry.grid(row=1, column=3, padx=5, pady=10, sticky=W)
        search_btn = Button(
            search_frame,
            text="Search",
            command=self.search_data,
            font=("Segoe UI", 12, "bold"),
            bg="#3498db",
            fg="white",
            activebackground="#2980b9",
            activeforeground="white",
            width=10,
            cursor="hand2"
        )
        search_btn.grid(row=1, column=4, padx=5, pady=10, sticky=W)
        showall_btn = Button(
            search_frame,
            text="Show All",
            command=self.show_all_data,
            font=("Segoe UI", 12, "bold"),
            bg="#3498db",
            fg="white",
            activebackground="#2980b9",
            activeforeground="white",
            width=10,
            cursor="hand2"
        )
        showall_btn.grid(row=1, column=5, padx=5, pady=10, sticky=W)

        # Table Frame
        table_frame = Frame(right_frame, bd=2, bg="white", relief=RIDGE)
        table_frame.place(x=10, y=90, width=710, height=580)
        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)
        self.student_table = ttk.Treeview(
            table_frame,
            columns=("id", "name", "dep", "year", "sem", "rollno", "gender", "phone", "dob", "email", "address", "photo"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        # Treeview Style
        style = ttk.Style()
        style.configure(
            "Treeview",
            font=("Segoe UI", 12),
            rowheight=25,
            background="#f9f9f9",
            foreground="#2c3e50",
            fieldbackground="#f9f9f9"
        )
        style.configure("Treeview.Heading", font=("Segoe UI", 12, "bold"), background="#2c3e50", foreground="white")
        style.map("Treeview", background=[('selected', '#3498db')])

        # Headings
        self.student_table.heading("id", text="Student ID")
        self.student_table.heading("name", text="Name")
        self.student_table.heading("dep", text="Department")
        self.student_table.heading("year", text="Year")
        self.student_table.heading("sem", text="Semester")
        self.student_table.heading("rollno", text="Roll No")
        self.student_table.heading("gender", text="Gender")
        self.student_table.heading("phone", text="Phone")
        self.student_table.heading("dob", text="DOB")
        self.student_table.heading("email", text="Email")
        self.student_table.heading("address", text="Address")
        self.student_table.heading("photo", text="Photo Sample")
        self.student_table["show"] = "headings"

        # Column Widths
        self.student_table.column("id", width=100)
        self.student_table.column("name", width=150)
        self.student_table.column("dep", width=100)
        self.student_table.column("year", width=80)
        self.student_table.column("sem", width=80)
        self.student_table.column("rollno", width=100)
        self.student_table.column("gender", width=80)
        self.student_table.column("phone", width=100)
        self.student_table.column("dob", width=100)
        self.student_table.column("email", width=150)
        self.student_table.column("address", width=150)
        self.student_table.column("photo", width=100)

        self.student_table.pack(fill=BOTH, expand=1)
        self.student_table.bind("<ButtonRelease>", self.get_cursor)
        self.fetch_data()

        # Camera Variables
        self.video_cap = None
        self.is_running = False
        self.face_classifier = cv2.CascadeClassifier("haarcascade_frontalface_alt.xml")
        self.img_id = 0
        self.student_id = ""
        self.camera_window = None
        self.camera_label = None

    def add_data(self):
        if self.var_dep.get() == "Select Department" or self.var_std_name.get() == "" or self.var_std_id.get() == "" or self.var_radio1.get() == "":
            messagebox.showerror("Error", "Fill data at every field", parent=self.root)
        else:
            try:
                conn = mysql.connector.connect(host="localhost", username="root", password="", database="FaceRecognition")
                my_cursor = conn.cursor()
                my_cursor.execute(
                    "INSERT INTO student VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)",
                    (
                        self.var_std_id.get(),
                        self.var_std_name.get(),
                        self.var_dep.get(),
                        self.var_year.get(),
                        self.var_semester.get(),
                        self.var_roll.get(),
                        self.var_gender.get(),
                        self.var_phone.get(),
                        self.var_dob.get(),
                        self.var_email.get(),
                        self.var_address.get(),
                        self.var_radio1.get()
                    )
                )
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success", "Data saved", parent=self.root)
            except Exception as es:
                messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)

    def fetch_data(self):
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="", database="FaceRecognition")
            my_cursor = conn.cursor()
            my_cursor.execute("SELECT * FROM student")
            data = my_cursor.fetchall()
            if data:
                self.student_table.delete(*self.student_table.get_children())
                for i in data:
                    self.student_table.insert("", END, values=i)
            conn.commit()
            conn.close()
        except Exception as es:
            messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)

    def get_cursor(self, event=""):
        cursor_focus = self.student_table.focus()
        content = self.student_table.item(cursor_focus)
        data = content["values"]
        if data:
            self.var_std_id.set(data[0])
            self.var_std_name.set(data[1])
            self.var_dep.set(data[2])
            self.var_year.set(data[3])
            self.var_semester.set(data[4])
            self.var_roll.set(data[5])
            self.var_gender.set(data[6])
            self.var_phone.set(data[7])
            self.var_dob.set(data[8])
            self.var_email.set(data[9])
            self.var_address.set(data[10])
            self.var_radio1.set(data[11])

    def update_data(self):
        if self.var_dep.get() == "Select Department" or self.var_std_name.get() == "" or self.var_std_id.get() == "" or self.var_radio1.get() == "":
            messagebox.showerror("Error", "Fill data at every field", parent=self.root)
        else:
            try:
                update = messagebox.askyesno("Update", "Do you want to update student details?", parent=self.root)
                if update:
                    conn = mysql.connector.connect(host="localhost", username="root", password="", database="FaceRecognition")
                    my_cursor = conn.cursor()
                    my_cursor.execute(
                        """UPDATE student SET std_name=%s, dep=%s, year=%s, semester=%s, roll=%s, gender=%s, 
                        phone=%s, dob=%s, email=%s, address=%s, photosample=%s WHERE std_id=%s""",
                        (
                            self.var_std_name.get(),
                            self.var_dep.get(),
                            self.var_year.get(),
                            self.var_semester.get(),
                            self.var_roll.get(),
                            self.var_gender.get(),
                            self.var_phone.get(),
                            self.var_dob.get(),
                            self.var_email.get(),
                            self.var_address.get(),
                            self.var_radio1.get(),
                            self.var_std_id.get()
                        )
                    )
                    conn.commit()
                    self.fetch_data()
                    conn.close()
                    messagebox.showinfo("Success", "Details updated", parent=self.root)
            except Exception as es:
                messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)

    def delete_data(self):
        if self.var_std_id.get() == "":
            messagebox.showerror("Error", "Student ID must be present", parent=self.root)
        else:
            try:
                delete = messagebox.askyesno("Confirm", "Do you want to delete this student's data?", parent=self.root)
                if delete:
                    conn = mysql.connector.connect(host="localhost", username="root", password="", database="FaceRecognition")
                    my_cursor = conn.cursor()
                    sql = "DELETE FROM student WHERE std_id=%s"
                    val = (self.var_std_id.get(),)
                    my_cursor.execute(sql, val)
                    conn.commit()
                    self.fetch_data()
                    conn.close()
                    messagebox.showinfo("Delete", "Successfully deleted student details", parent=self.root)
            except Exception as es:
                messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)

    def reset_data(self):
        self.var_dep.set("Select Department")
        self.var_year.set("Select Year")
        self.var_semester.set("Select Semester")
        self.var_std_id.set("")
        self.var_std_name.set("")
        self.var_roll.set("")
        self.var_gender.set("Select Gender")
        self.var_dob.set("")
        self.var_email.set("")
        self.var_phone.set("")
        self.var_address.set("")
        self.var_radio1.set("")
        self.var_search_by.set("Select")
        self.var_search_txt.set("")

    def search_data(self):
        if self.var_search_by.get() == "Select" or self.var_search_txt.get() == "":
            messagebox.showerror("Error", "Select search criteria and enter search value", parent=self.root)
            return
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="", database="FaceRecognition")
            my_cursor = conn.cursor()
            search_field = ""
            if self.var_search_by.get() == "Roll_No":
                search_field = "roll"
            elif self.var_search_by.get() == "Name":
                search_field = "std_name"
            elif self.var_search_by.get() == "Phone_No":
                search_field = "phone"
            
            query = f"SELECT * FROM student WHERE {search_field} LIKE %s"
            my_cursor.execute(query, (f"%{self.var_search_txt.get()}%",))
            data = my_cursor.fetchall()
            if data:
                self.student_table.delete(*self.student_table.get_children())
                for i in data:
                    self.student_table.insert("", END, values=i)
                messagebox.showinfo("Success", f"Found {len(data)} record(s)", parent=self.root)
            else:
                self.student_table.delete(*self.student_table.get_children())
                messagebox.showinfo("Info", "No records found", parent=self.root)
            conn.commit()
            conn.close()
        except Exception as es:
            messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)

    def show_all_data(self):
        self.fetch_data()
        messagebox.showinfo("Success", "All records displayed", parent=self.root)

    def start_camera(self):
        if self.is_running:
            return
        if self.var_dep.get() == "Select Department" or self.var_std_name.get() == "" or self.var_std_id.get() == "" or self.var_radio1.get() == "":
            messagebox.showerror("Error", "Fill data at every field", parent=self.root)
            return

        try:
            # Create pop-up window for camera feed
            self.camera_window = Toplevel(self.root)
            self.camera_window.geometry("450x450+500+200")
            self.camera_window.title("Camera Feed")
            self.camera_window.resizable(False, False)

            # Camera feed label in pop-up
            self.camera_label = Label(self.camera_window, bg="#000000")
            self.camera_label.pack(fill=BOTH, expand=True)

            # Initialize camera
            self.video_cap = cv2.VideoCapture(0)
            if not self.video_cap.isOpened():
                messagebox.showerror("Error", "Failed to access camera", parent=self.camera_window)
                self.camera_window.destroy()
                self.camera_window = None
                self.camera_label = None
                return

            # Ensure data directory exists
            if not os.path.exists("data"):
                os.makedirs("data")

            self.is_running = True
            self.student_id = self.var_std_id.get()
            self.img_id = 0
            self.stop_button.config(state=NORMAL)
            self.update_camera()
            self.update_database()
        except Exception as es:
            messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)
            if self.camera_window:
                self.camera_window.destroy()
                self.camera_window = None
                self.camera_label = None

    def stop_camera(self):
        if self.is_running:
            self.is_running = False
            if self.video_cap:
                self.video_cap.release()
                self.video_cap = None
            if self.camera_window:
                self.camera_window.destroy()
                self.camera_window = None
                self.camera_label = None
            self.stop_button.config(state=DISABLED)
            messagebox.showinfo("Result", "Dataset generation completed", parent=self.root)

    def update_database(self):
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="", database="FaceRecognition")
            my_cursor = conn.cursor()
            my_cursor.execute(
                """UPDATE student SET std_name=%s, dep=%s, year=%s, semester=%s, roll=%s, gender=%s, 
                phone=%s, dob=%s, email=%s, address=%s, photosample=%s WHERE std_id=%s""",
                (
                    self.var_std_name.get(),
                    self.var_dep.get(),
                    self.var_year.get(),
                    self.var_semester.get(),
                    self.var_roll.get(),
                    self.var_gender.get(),
                    self.var_phone.get(),
                    self.var_dob.get(),
                    self.var_email.get(),
                    self.var_address.get(),
                    self.var_radio1.get(),
                    self.student_id
                )
            )
            conn.commit()
            self.fetch_data()
            self.reset_data()
            conn.close()
        except Exception as es:
            messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)

    def update_camera(self):
        if not self.is_running or not self.camera_window:
            return

        ret, frame = self.video_cap.read()
        if ret:
            # Detect and crop face
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = self.face_classifier.detectMultiScale(gray, 1.3, 5)
            face_cropped = None
            for (x, y, w, h) in faces:
                face_cropped = frame[y:y+h, x:x+w]
                break

            if face_cropped is not None:
                self.img_id += 1
                face = cv2.resize(face_cropped, (450, 450))
                face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)
                file_path = f"data/user.{self.student_id}.{self.img_id}.jpg"
                cv2.imwrite(file_path, face)
                cv2.putText(face, str(self.img_id), (50, 50), cv2.FONT_HERSHEY_COMPLEX, 2, (255, 255, 255), 2)

                # Convert to Tkinter-compatible image
                face_rgb = cv2.cvtColor(face, cv2.COLOR_GRAY2RGB)
                face_pil = Image.fromarray(face_rgb)
                face_pil = face_pil.resize((450, 450), Image.LANCZOS)
                self.photo_img = ImageTk.PhotoImage(face_pil)
                self.camera_label.config(image=self.photo_img)
                self.camera_label.image = self.photo_img

            if self.img_id >= 100:
                self.stop_camera()
                return

            self.root.after(10, self.update_camera)
        else:
            messagebox.showerror("Error", "Failed to grab frame", parent=self.camera_window)
            self.stop_camera()

if __name__ == "__main__":
    root = Tk()
    obj = Student(root)
    root.mainloop()