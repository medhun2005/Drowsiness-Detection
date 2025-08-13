import cv2
import dlib
import time
import serial
from scipy.spatial import distance

# ----------------- CONFIGURATION -----------------
ARDUINO_PORT = "COM3"  # Change to your Arduino COM port
BAUD_RATE = 9600
EYE_AR_THRESH = 0.25    # Eye Aspect Ratio threshold
EYE_AR_CONSEC_FRAMES = 20  # Frames to count as closed eyes
# --------------------------------------------------

# Connect to Arduino
ser = serial.Serial(ARDUINO_PORT, BAUD_RATE, timeout=1)
time.sleep(2)  # Wait for connection

# Load face detector and predictor
detector = dlib.get_frontal_face_detector()
predictor = dlib.shape_predictor("shape_predictor_68_face_landmarks.dat")

# Eye landmark indexes
(lStart, lEnd) = (42, 48)
(rStart, rEnd) = (36, 42)

# Eye aspect ratio function
def eye_aspect_ratio(eye):
    A = distance.euclidean(eye[1], eye[5])
    B = distance.euclidean(eye[2], eye[4])
    C = distance.euclidean(eye[0], eye[3])
    ear = (A + B) / (2.0 * C)
    return ear

# Start video stream
cap = cv2.VideoCapture(0)
COUNTER = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    rects = detector(gray, 0)

    for rect in rects:
        shape = predictor(gray, rect)
        shape = [(shape.part(i).x, shape.part(i).y) for i in range(68)]

        leftEye = shape[lStart:lEnd]
        rightEye = shape[rStart:rEnd]
        leftEAR = eye_aspect_ratio(leftEye)
        rightEAR = eye_aspect_ratio(rightEye)
        ear = (leftEAR + rightEAR) / 2.0

        if ear < EYE_AR_THRESH:
            COUNTER += 1
            if COUNTER >= EYE_AR_CONSEC_FRAMES:
                print("Drowsiness detected!")
                ser.write(b'1')  # Send signal to Arduino
        else:
            COUNTER = 0
            ser.write(b'0')  # No drowsiness

    cv2.imshow("Frame", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
ser.close()
