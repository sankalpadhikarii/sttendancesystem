from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import os
import cv2
import numpy as np
import mysql.connector

class Face_Recognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        btnface = Button(self.root, text="Face Recognizer", command=self.face_recognition, cursor="hand2", bg="white", bd=2, relief=RIDGE)
        btnface.place(x=10, y=320, width=200, height=45)

    def face_recognition(self):
        def draw_boundary(img, classifier, scaleFactor, minNeighbors, color, text, clf):
            if img is None or img.size == 0:
                return []
            
            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)
            coordinates = []

            # Open database connection once
            conn = mysql.connector.connect(host="localhost", username="root", password="", database="FaceRecognition")
            my_cursor = conn.cursor()

            for (x, y, w, h) in features:
                cv2.rectangle(img, (x, y), (x+w, y+h), (22, 22, 22), 3)
                id, predict = clf.predict(gray_image[y:y+h, x:x+w])
                confidence = int(100 * (1 - predict / 300))  # Adjust based on LBPH confidence scale

                # Use parameterized queries to prevent SQL injection
                my_cursor.execute("SELECT std_name FROM student WHERE std_id = %s", (id,))
                n = my_cursor.fetchone()
                n = n[0] if n else "Unknown"

                my_cursor.execute("SELECT roll FROM student WHERE std_id = %s", (id,))
                r = my_cursor.fetchone()
                r = r[0] if r else "Unknown"

                my_cursor.execute("SELECT dep FROM student WHERE std_id = %s", (id,))
                d = my_cursor.fetchone()
                d = d[0] if d else "Unknown"

                my_cursor.execute("SELECT std_id FROM student WHERE std_id = %s", (id,))
                i = my_cursor.fetchone()
                i = i[0] if i else "Unknown"

                if confidence > 90:
                    cv2.putText(img, f"Roll: {r}", (x, y+55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                    cv2.putText(img, f"Name: {n}", (x, y+75), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                    cv2.putText(img, f"StudentID: {i}", (x, y+95), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                    cv2.putText(img, f"Department: {d}", (x, y+105), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                else:
                    cv2.rectangle(img, (x, y), (x+w, y+h), (0, 0, 255), 3)
                    cv2.putText(img, "Unknown Face", (x, y+55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)

                coordinates.append([x, y, w, h])

            conn.close()  # Close database connection
            return coordinates

        def recognize(img, clf, faceCascade):
            coordinates = draw_boundary(img, faceCascade, 1.1, 10, (255, 255, 255), "Face", clf)
            return img

        # Initialize face cascade and classifier
        faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_alt.xml")
        if faceCascade.empty():
            print("Error: Could not load Haar Cascade classifier.")
            return

        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read("lbphc.xml")

        # Initialize video capture
        video_cap = cv2.VideoCapture(0)
        if not video_cap.isOpened():
            print("Error: Could not open webcam.")
            return

        while True:
            ret, img = video_cap.read()
            if not ret or img is None:
                print("Error: Failed to capture image from webcam.")
                continue

            img = recognize(img, clf, faceCascade)
            cv2.imshow("Face Recognition", img)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

        # Cleanup
        video_cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()