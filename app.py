import cv2
from cvzone.HandTrackingModule import HandDetector
import serial
import time

arduino = serial.Serial('COM14', 9600)
time.sleep(2)
cap = cv2.VideoCapture(0)
detector = HandDetector(detectionCon=0.8)
while True:
    success, img = cap.read()
    hands, img = detector.findHands(img)
    if hands:
        hand = hands[0]
        x, y = hand["lmList"][8][0], hand["lmList"][8][1]
        angle = int((y / 480) * 180) 
        angle = max(0, min(180, angle))
        arduino.write((str(angle) + '\n').encode())
    cv2.imshow("Cam", img)
    cv2.waitKey(1)