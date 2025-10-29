import cv2
import numpy as np
import matplotlib.pyplot as plt

face_detect=cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
cam=cv2.VideoCapture(0)
while True:
    ret, frame=cam.read()
    if not ret:
     break

    gray_frame=cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    face_detected_faces=face_detect.detectMultiScale(gray_frame, scaleFactor=1.3, minNeighbors=5)
    for (x, y, w, h) in face_detected_faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 5)
        
    cv2.imshow('Original Frame', frame)
    if cv2.waitKey(1) & 0xFF==ord('q'):
     cam.release()
     cv2.destroyAllWindows()
     break

print("Code executed successfully.")

