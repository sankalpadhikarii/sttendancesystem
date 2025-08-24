from tkinter import *
from tkinter import ttk
from tkinter import filedialog
from tkinter import messagebox
from PIL import Image, ImageTk
import mysql.connector
import cv2
import os
import csv
from datetime import datetime

class Attendance:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        # Variables for entry fields
        self.var_att_id = StringVar()
        self.var_name = StringVar()
        self.var_roll = StringVar()
        self.var_dep = StringVar()
        self.var_time = StringVar()
        self.var_date = StringVar()

        # Background
        try:
            bg_img = Image.open("images/bg.jpg")  # Use relative path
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
            text="Attendance Management",
            font=("Segoe UI", 30, "bold"),
            bg="#2c3e50",
            fg="white",
            pady=10
        )
        title_lbl.place(x=0, y=0, width=1530, height=60)

        # Left Label Frame
        left_frame = LabelFrame(
            self.root,
            bd=2,
            bg="white",
            relief=RIDGE,
            text="Attendance Details",
            font=("Segoe UI", 16, "bold"),
            fg="#2c3e50"
        )
        left_frame.place(x=20, y=80, width=740, height=690)

        left_inside_frame = Frame(left_frame, bg="white", bd=2, relief=RIDGE)
        left_inside_frame.place(x=10, y=10, width=720, height=450)

        # Attendance ID
        attId_label = Label(left_inside_frame, text="Attendance ID:", font=("Segoe UI", 14, "bold"), bg="white")
        attId_label.grid(row=1, column=1, padx=20, pady=15, sticky=W)
        attId_entry = ttk.Entry(left_inside_frame, textvariable=self.var_att_id, width=20, font=("Segoe UI", 12))
        attId_entry.grid(row=1, column=2, padx=10, pady=15, sticky=W)

        # Name
        aname_label = Label(left_inside_frame, text="Name:", font=("Segoe UI", 14, "bold"), bg="white")
        aname_label.grid(row=2, column=1, padx=20, pady=15, sticky=W)
        aname_entry = ttk.Entry(left_inside_frame, textvariable=self.var_name, width=20, font=("Segoe UI", 12))
        aname_entry.grid(row=2, column=2, padx=10, pady=15, sticky=W)

        # Roll No
        aroll_label = Label(left_inside_frame, text="Roll No:", font=("Segoe UI", 14, "bold"), bg="white")
        aroll_label.grid(row=3, column=1, padx=20, pady=15, sticky=W)
        aroll_entry = ttk.Entry(left_inside_frame, textvariable=self.var_roll, width=20, font=("Segoe UI", 12))
        aroll_entry.grid(row=3, column=2, padx=10, pady=15, sticky=W)

        # Department
        adepart_label = Label(left_inside_frame, text="Department:", font=("Segoe UI", 14, "bold"), bg="white")
        adepart_label.grid(row=4, column=1, padx=20, pady=15, sticky=W)
        adepart_entry = ttk.Entry(left_inside_frame, textvariable=self.var_dep, width=20, font=("Segoe UI", 12))
        adepart_entry.grid(row=4, column=2, padx=10, pady=15, sticky=W)

        # Time
        atime_label = Label(left_inside_frame, text="Time:", font=("Segoe UI", 14, "bold"), bg="white")
        atime_label.grid(row=5, column=1, padx=20, pady=15, sticky=W)
        atime_entry = ttk.Entry(left_inside_frame, textvariable=self.var_time, width=20, font=("Segoe UI", 12))
        atime_entry.grid(row=5, column=2, padx=10, pady=15, sticky=W)

        # Date
        attdate_label = Label(left_inside_frame, text="Date:", font=("Segoe UI", 14, "bold"), bg="white")
        attdate_label.grid(row=6, column=1, padx=20, pady=15, sticky=W)
        attdate_entry = ttk.Entry(left_inside_frame, textvariable=self.var_date, width=20, font=("Segoe UI", 12))
        attdate_entry.grid(row=6, column=2, padx=10, pady=15, sticky=W)

        # Button Frame
        btn_frame1 = Frame(left_frame, bg="white", bd=2, relief=RIDGE)
        btn_frame1.place(x=10, y=470, width=700, height=60)

        save_btn = Button(
            btn_frame1,
            text="Import CSV",
            command=self.importCsv,
            font=("Segoe UI", 14, "bold"),
            bg="#3498db",
            fg="white",
            activebackground="#2980b9",
            activeforeground="white",
            width=12,
            cursor="hand2"
        )
        save_btn.grid(row=0, column=1, padx=10, pady=10)

        del_btn = Button(
            btn_frame1,
            text="Export CSV",
            command=self.exportCsv,
            font=("Segoe UI", 14, "bold"),
            bg="#e74c3c",
            fg="white",
            activebackground="#c0392b",
            activeforeground="white",
            width=12,
            cursor="hand2"
        )
        del_btn.grid(row=0, column=2, padx=10, pady=10)

        update_btn = Button(
            btn_frame1,
            text="Update",
            command=self.update_data,
            font=("Segoe UI", 14, "bold"),
            bg="#2ecc71",
            fg="white",
            activebackground="#27ae60",
            activeforeground="white",
            width=12,
            cursor="hand2"
        )
        update_btn.grid(row=0, column=3, padx=10, pady=10)

        reset_btn = Button(
            btn_frame1,
            text="Reset",
            command=self.reset_data,
            font=("Segoe UI", 14, "bold"),
            bg="#f1c40f",
            fg="white",
            activebackground="#f39c12",
            activeforeground="white",
            width=12,
            cursor="hand2"
        )
        reset_btn.grid(row=0, column=4, padx=10, pady=10)

        # Right Label Frame
        right_frame = LabelFrame(
            self.root,
            bd=2,
            bg="white",
            relief=RIDGE,
            text="Attendance Data",
            font=("Segoe UI", 16, "bold"),
            fg="#2c3e50"
        )
        right_frame.place(x=780, y=80, width=730, height=690)

        table_frame = Frame(right_frame, bd=2, bg="white", relief=RIDGE)
        table_frame.place(x=10, y=10, width=710, height=660)

        # Scrollbars
        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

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

        self.Att_table = ttk.Treeview(
            table_frame,
            columns=("id", "name", "dep", "rollno", "time"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.Att_table.xview)
        scroll_y.config(command=self.Att_table.yview)

        # Headings
        self.Att_table.heading("id", text="Attendance ID")
        self.Att_table.heading("name", text="Name")
        self.Att_table.heading("dep", text="Department")
        self.Att_table.heading("rollno", text="Roll No")
        self.Att_table.heading("time", text="Time")
        self.Att_table["show"] = "headings"

        # Column Widths
        self.Att_table.column("id", width=100)
        self.Att_table.column("name", width=150)
        self.Att_table.column("dep", width=120)
        self.Att_table.column("rollno", width=100)
        self.Att_table.column("time", width=100)

        self.Att_table.pack(fill=BOTH, expand=1)
        self.Att_table.bind("<ButtonRelease>", self.get_cursor)

    def fetchData(self, rows):
        self.Att_table.delete(*self.Att_table.get_children())
        for row in rows:
            if len(row) >= 5:
                # Ensure all elements are strings
                formatted_row = [str(item) for item in [row[0], row[2], row[3], row[1], row[4]]]
                self.Att_table.insert("", END, values=formatted_row)
            else:
                print(f"[WARNING] Skipping invalid row: {row}")

    def importCsv(self):
        try:
            global mydata
            mydata = []
            file_path = filedialog.askopenfilename(
                initialdir=os.getcwd(),
                title="Open CSV",
                filetypes=(("CSV File", "*.csv"), ("All Files", "*.*")),
                parent=self.root
            )
            if not file_path:
                messagebox.showwarning("Warning", "No file selected", parent=self.root)
                return

            with open(file_path, newline="") as myfile:
                csvread = csv.reader(myfile, delimiter=",")
                next(csvread, None)  # Skip header
                for row in csvread:
                    mydata.append([str(item) for item in row])  # Convert all to strings

            if mydata:
                self.fetchData(mydata)
                # Save to database
                self.save_to_database(mydata)
                messagebox.showinfo("Success", f"Imported {len(mydata)} rows from {os.path.basename(file_path)}", parent=self.root)
            else:
                messagebox.showwarning("Warning", "CSV file is empty", parent=self.root)

        except FileNotFoundError:
            messagebox.showerror("Error", "Selected file not found", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to import CSV: {str(e)}", parent=self.root)

    def exportCsv(self):
        try:
            if not self.Att_table.get_children():
                messagebox.showwarning("Warning", "No data to export", parent=self.root)
                return

            file_path = filedialog.asksaveasfilename(
                initialdir=os.getcwd(),
                title="Save CSV",
                filetypes=(("CSV File", "*.csv"), ("All Files", "*.*")),
                defaultextension=".csv",
                parent=self.root
            )
            if not file_path:
                messagebox.showwarning("Warning", "No file selected", parent=self.root)
                return

            with open(file_path, "w", newline="") as myfile:
                csvwrite = csv.writer(myfile, delimiter=",")
                csvwrite.writerow(["Attendance ID", "Roll No", "Name", "Department", "Time"])
                for item in self.Att_table.get_children():
                    row = [str(val) for val in self.Att_table.item(item)["values"]]  # Ensure strings
                    csvwrite.writerow([row[0], row[3], row[1], row[2], row[4]])  # Reorder to match import

            messagebox.showinfo("Success", f"Exported data to {os.path.basename(file_path)}", parent=self.root)

        except Exception as e:
            messagebox.showerror("Error", f"Failed to export CSV: {str(e)}", parent=self.root)

    def get_cursor(self, event=""):
        cursor_row = self.Att_table.focus()
        contents = self.Att_table.item(cursor_row)
        row = contents['values']
        if row:
            self.var_att_id.set(row[0])
            self.var_name.set(row[1])
            self.var_dep.set(row[2])
            self.var_roll.set(row[3])
            self.var_time.set(row[4])
            self.var_date.set("")  # Date not shown in table

    def reset_data(self):
        self.var_att_id.set("")
        self.var_name.set("")
        self.var_roll.set("")
        self.var_dep.set("")
        self.var_time.set("")
        self.var_date.set("")

    def update_data(self):
        selected = self.Att_table.focus()
        if not selected:
            messagebox.showwarning("Warning", "No row selected", parent=self.root)
            return

        try:
            conn = mysql.connector.connect(
                host="localhost",
                username="root",
                password="",  # Update with secure password
                database="FaceRecognition"
            )
            my_cursor = conn.cursor()
            my_cursor.execute(
                """UPDATE attendance SET roll=%s, std_name=%s, dep=%s, time=%s, date=%s WHERE att_id=%s""",
                (
                    self.var_roll.get(),
                    self.var_name.get(),
                    self.var_dep.get(),
                    self.var_time.get(),
                    self.var_date.get(),
                    self.var_att_id.get()
                )
            )
            conn.commit()
            conn.close()

            updated_row = (
                self.var_att_id.get(),
                self.var_name.get(),
                self.var_dep.get(),
                self.var_roll.get(),
                self.var_time.get()
            )
            self.Att_table.item(selected, values=updated_row)
            messagebox.showinfo("Success", "Record updated successfully", parent=self.root)

        except Exception as e:
            messagebox.showerror("Error", f"Failed to update record: {str(e)}", parent=self.root)

    def save_to_database(self, rows):
        try:
            conn = mysql.connector.connect(
                host="localhost",
                username="root",
                password="",  # Update with secure password
                database="FaceRecognition"
            )
            my_cursor = conn.cursor()
            for row in rows:
                if len(row) >= 5:
                    # Generate unique att_id if not provided
                    att_id = row[0] if row[0] else f"ATT_{int(datetime.now().timestamp())}"
                    my_cursor.execute(
                        """INSERT INTO attendance (att_id, roll, std_name, dep, time, date)
                        VALUES (%s, %s, %s, %s, %s, %s)""",
                        (
                            att_id,
                            row[1],  # roll
                            row[2],  # name
                            row[3],  # dep
                            row[4],  # time
                            datetime.now().strftime("%Y-%m-%d")  # date
                        )
                    )
            conn.commit()
            conn.close()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save to database: {str(e)}", parent=self.root)

    def mark_attendance(self, std_id):
        try:
            # Convert std_id to string to avoid type mismatch
            std_id = str(std_id)
            conn = mysql.connector.connect(
                host="localhost",
                username="root",
                password="",  # Update with secure password
                database="FaceRecognition"
            )
            my_cursor = conn.cursor()
            # Fetch student details
            my_cursor.execute("SELECT std_name, roll, dep FROM student WHERE std_id=%s", (std_id,))
            student = my_cursor.fetchone()
            if not student:
                messagebox.showerror("Error", f"Student ID {std_id} not found", parent=self.root)
                conn.close()
                return

            std_name, roll, dep = student
            now = datetime.now()
            time_str = now.strftime("%H:%M:%S")
            date_str = now.strftime("%Y-%m-%d")
            att_id = f"ATT_{int(now.timestamp())}"

            # Insert attendance record
            my_cursor.execute(
                """INSERT INTO attendance (att_id, roll, std_name, dep, time, date)
                VALUES (%s, %s, %s, %s, %s, %s)""",
                (att_id, roll, std_name, dep, time_str, date_str)
            )
            conn.commit()
            conn.close()

            # Update table
            self.Att_table.insert("", END, values=(att_id, std_name, dep, roll, time_str))
            messagebox.showinfo("Success", f"Attendance marked for {std_name} (ID: {std_id})", parent=self.root)

        except Exception as e:
            messagebox.showerror("Error", f"Failed to mark attendance: {str(e)}", parent=self.root)

if __name__ == "__main__":
    root = Tk()
    obj = Attendance(root)
    root.mainloop()