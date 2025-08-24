import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
import hashlib

class LoginSignupApp:
    def __init__(self, root):
        self.root = root
        self.root.geometry("600x400+400+200")
        self.root.title("Verification")
        self.root.configure(bg="#f0f4f8")
        self.root.resizable(False, False)

        # Variables
        self.login_username = tk.StringVar()
        self.login_password = tk.StringVar()
        self.signup_username = tk.StringVar()
        self.signup_password = tk.StringVar()
        self.signup_confirm_password = tk.StringVar()

        # Main container
        self.container = tk.Frame(self.root, bg="#f0f4f8")
        self.container.pack(expand=True, fill="both")

        # Create login and signup frames
        self.login_frame = tk.Frame(self.container, bg="#f0f4f8")
        self.signup_frame = tk.Frame(self.container, bg="#f0f4f8")

        # Build UI for both frames
        self.create_login_frame()
        self.create_signup_frame()

        # Show login frame by default
        self.show_frame(self.login_frame)

    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def create_login_frame(self):
        tk.Label(
            self.login_frame,
            text="Login",
            font=("Segoe UI", 24, "bold"),
            bg="#f0f4f8",
            fg="#2c3e50"
        ).pack(pady=20)

        form_frame = tk.Frame(self.login_frame, bg="#f0f4f8")
        form_frame.pack(pady=10)

        tk.Label(
            form_frame,
            text="Username:",
            font=("Segoe UI", 12),
            bg="#f0f4f8",
            fg="#2c3e50"
        ).grid(row=0, column=0, padx=10, pady=5, sticky="e")
        ttk.Entry(
            form_frame,
            textvariable=self.login_username,
            width=30,
            font=("Segoe UI", 12)
        ).grid(row=0, column=1, padx=10, pady=5)

        tk.Label(
            form_frame,
            text="Password:",
            font=("Segoe UI", 12),
            bg="#f0f4f8",
            fg="#2c3e50"
        ).grid(row=1, column=0, padx=10, pady=5, sticky="e")
        ttk.Entry(
            form_frame,
            textvariable=self.login_password,
            width=30,
            font=("Segoe UI", 12),
            show="*"
        ).grid(row=1, column=1, padx=10, pady=5)

        ttk.Button(
            self.login_frame,
            text="Login",
            command=self.login,
            style="TButton"
        ).pack(pady=20)

        tk.Label(
            self.login_frame,
            text="Don't have an account?",
            font=("Segoe UI", 10),
            bg="#f0f4f8",
            fg="#2c3e50"
        ).pack()
        tk.Button(
            self.login_frame,
            text="Sign Up",
            font=("Segoe UI", 10, "underline"),
            bg="#f0f4f8",
            fg="#3498db",
            bd=0,
            command=lambda: self.show_frame(self.signup_frame)
        ).pack()

        style = ttk.Style()
        style.configure("TButton", font=("Segoe UI", 12), padding=10)
        style.map("TButton", background=[("active", "#2980b9")])

    def create_signup_frame(self):
        tk.Label(
            self.signup_frame,
            text="Sign Up",
            font=("Segoe UI", 24, "bold"),
            bg="#f0f4f8",
            fg="#2c3e50"
        ).pack(pady=20)

        form_frame = tk.Frame(self.signup_frame, bg="#f0f4f8")
        form_frame.pack(pady=10)

        tk.Label(
            form_frame,
            text="Username:",
            font=("Segoe UI", 12),
            bg="#f0f4f8",
            fg="#2c3e50"
        ).grid(row=0, column=0, padx=10, pady=5, sticky="e")
        ttk.Entry(
            form_frame,
            textvariable=self.signup_username,
            width=30,
            font=("Segoe UI", 12)
        ).grid(row=0, column=1, padx=10, pady=5)

        tk.Label(
            form_frame,
            text="Password:",
            font=("Segoe UI", 12),
            bg="#f0f4f8",
            fg="#2c3e50"
        ).grid(row=1, column=0, padx=10, pady=5, sticky="e")
        ttk.Entry(
            form_frame,
            textvariable=self.signup_password,
            width=30,
            font=("Segoe UI", 12),
            show="*"
        ).grid(row=1, column=1, padx=10, pady=5)

        tk.Label(
            form_frame,
            text="Confirm Password:",
            font=("Segoe UI", 12),
            bg="#f0f4f8",
            fg="#2c3e50"
        ).grid(row=2, column=0, padx=10, pady=5, sticky="e")
        ttk.Entry(
            form_frame,
            textvariable=self.signup_confirm_password,
            width=30,
            font=("Segoe UI", 12),
            show="*"
        ).grid(row=2, column=1, padx=10, pady=5)

        ttk.Button(
            self.signup_frame,
            text="Sign Up",
            command=self.signup,
            style="TButton"
        ).pack(pady=20)

        tk.Label(
            self.signup_frame,
            text="Already have an account?",
            font=("Segoe UI", 10),
            bg="#f0f4f8",
            fg="#2c3e50"
        ).pack()
        tk.Button(
            self.signup_frame,
            text="Login",
            font=("Segoe UI", 10, "underline"),
            bg="#f0f4f8",
            fg="#3498db",
            bd=0,
            command=lambda: self.show_frame(self.login_frame)
        ).pack()

    def show_frame(self, frame):
        self.login_frame.pack_forget()
        self.signup_frame.pack_forget()
        frame.pack(expand=True, fill="both")

    def login(self):
        username = self.login_username.get().strip()
        password = self.login_password.get()

        if not username or not password:
            messagebox.showerror("Error", "Please fill in all fields")
            return

        try:
            conn = mysql.connector.connect(
                host="localhost",
                username="root",
                password="",
                database="FaceRecognition"
            )
            cursor = conn.cursor()
            cursor.execute("SELECT password FROM users WHERE username = %s", (username,))
            result = cursor.fetchone()

            if result:
                stored_password = result[0]
                input_password_hash = self.hash_password(password)
                if stored_password == input_password_hash:
                    messagebox.showinfo("Success", f"Welcome, {username}!")
                    self.clear_login_fields()
                    self.root.destroy()
                    import main
                    root = tk.Tk()
                    app = main.Face_Recognition_System(root, logged_in=True)
                    root.mainloop()
                else:
                    messagebox.showerror("Error", "Invalid password")
            else:
                messagebox.showerror("Error", "Username not found")
                
            conn.close()
        except mysql.connector.Error as e:
            messagebox.showerror("Error", f"Database error: {e}")

    def signup(self):
        username = self.signup_username.get().strip()
        password = self.signup_password.get()
        confirm_password = self.signup_confirm_password.get()

        if not username or not password or not confirm_password:
            messagebox.showerror("Error", "Please fill in all fields")
            return

        if password != confirm_password:
            messagebox.showerror("Error", "Passwords do not match")
            return

        try:
            conn = mysql.connector.connect(
                host="localhost",
                username="root",
                password="",
                database="FaceRecognition"
            )
            cursor = conn.cursor()
            cursor.execute("SELECT username FROM users WHERE username = %s", (username,))
            if cursor.fetchone():
                messagebox.showerror("Error", "Username already exists")
            else:
                hashed_password = self.hash_password(password)
                cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", 
                             (username, hashed_password))
                conn.commit()
                messagebox.showinfo("Success", "Account created successfully!")
                self.clear_signup_fields()
                self.show_frame(self.login_frame)
            conn.close()
        except mysql.connector.Error as e:
            messagebox.showerror("Error", f"Database error: {e}")

    def clear_login_fields(self):
        self.login_username.set("")
        self.login_password.set("")

    def clear_signup_fields(self):
        self.signup_username.set("")
        self.signup_password.set("")
        self.signup_confirm_password.set("")

if __name__ == "__main__":
    root = tk.Tk()
    app = LoginSignupApp(root)
    root.mainloop()