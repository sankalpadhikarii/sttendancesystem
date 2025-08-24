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
        def draw_boundary(img, classifier, scaleFactor, minNeighbors, color, text, clf, conn):
            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)

            coordinates = []

            my_cursor = conn.cursor()
            for (x, y, w, h) in features:
                cv2.rectangle(img, (x, y), (x+w, y+h), (22, 22, 22), 3)
                id, predict = clf.predict(gray_image[y:y+h, x:x+w])
                confidence = int(100 * (1 - predict / 300))  # Adjusted for LBPH

                # Single query for all fields to improve efficiency
                conn = mysql.connector.connect(host="localhost", username="root", password="", database="FaceRecognition")
                my_cursor=conn.cursor()
                my_cursor.execute("SELECT std_name, roll, dep, std_id FROM student WHERE std_id = %s", (id,))
                result = my_cursor.fetchone()
                if result:
                    n, r, d, i = result
                    n = "+".join([str(n)]) if n else "Unknown"
                    r = "+".join([str(r)]) if r else "Unknown"
                    d = "+".join([str(d)]) if d else "Unknown"
                    i = "+".join([str(i)]) if i else "Unknown"
                else:
                    n = r = d = i = "Unknown"

                if confidence > 75:
                    cv2.putText(img, f"Roll:{r}", (x, y-55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                    cv2.putText(img, f"Name:{n}", (x, y-75), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                    cv2.putText(img, f"StudentID:{i}", (x, y-95), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                    cv2.putText(img, f"Department:{d}", (x, y-105), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                else:
                    cv2.rectangle(img, (x, y), (x+w, y+h), (0, 0, 255), 3)
                    cv2.putText(img, "Unknown Face", (x, y+55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)

                coordinates.append([x, y, w, h])

            my_cursor.close()
            return coordinates

        def recognize(img, clf, faceCascade, conn):
            coordinates = draw_boundary(img, faceCascade, 1.1, 10, (255, 255, 255), "Face", clf, conn)
            return img

        try:
            # Load Haar cascade
            faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_alt.xml")
            if faceCascade.empty():
                raise Exception("Error: Could not load haarcascade_frontalface_alt.xml")

            # Load trained model
            clf = cv2.face.LBPHFaceRecognizer_create()
            clf.read("lbphc.xml")

            # Connect to database
            conn = mysql.connector.connect(host="localhost", username="root", password="", database="FaceRecognition")

            # Open webcam
            video_cap = cv2.VideoCapture(0)
            if not video_cap.isOpened():
                raise Exception("Error: Could not open webcam")

            while True:
                ret, img = video_cap.read()
                if not ret:
                    print("Error: Failed to capture image")
                    break

                img = recognize(img, clf, faceCascade, conn)
                cv2.imshow("Face Recognition", img)

                if cv2.waitKey(1) == ord('q'):
                    break

        except Exception as e:
            print(f"Error: {e}")
        finally:
            # Clean up resources
            if 'video_cap' in locals():
                video_cap.release()
            cv2.destroyAllWindows()
            if 'conn' in locals():
                conn.close()

if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()