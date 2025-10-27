import cv2
import numpy as np
import matplotlib.pyplot as plt

cam=cv2.VideoCapture(0)
while True:
    ret, frame=cam.read()
    if not ret:
        break

    gray_frame=cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    cv2.rectangle(frame, (50, 50), (200, 200), (255, 0, 0), 2)
    cv2.imshow('Original Frame', frame)
    if cv2.waitKey(1) & 0xFF==ord('q'):
        break