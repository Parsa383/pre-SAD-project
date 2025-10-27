import cv2
import numpy as np
import matplotlib.pyplot as plt

cam=cv2.VideoCapture(0)
while True:
    ret, frame=cam.read()
    if not ret:
        break

    gray_frame=cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    edges=cv2.Canny(gray_frame, 100, 200)

    cv2.imshow('Original Frame', frame)
    cv2.imshow('Gray Frame', gray_frame)
    cv2.imshow('Edge Detected Frame', edges)

    if cv2.waitKey(1) & 0xFF==ord('q'):
        break