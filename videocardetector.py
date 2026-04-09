import cv2
import time

# ---------------- VIDEO PATH ----------------
cap = cv2.VideoCapture(r"C:\Users\mayur\Downloads\los_angeles.mp4")

# ---------------- CAR CASCADE ----------------
car_cascade = cv2.CascadeClassifier(r"C:\Users\mayur\Downloads\haarcascade_car.xml")

# Check cascade loaded or not
if car_cascade.empty():
    print("❌ Cascade file load nahi hui. Path check karo.")
    exit()

if not cap.isOpened():
    print("❌ Video open nahi hua")
    exit()

# ---------------- FPS VARIABLES ----------------
prev_time = 0

while True:
    ret, frame = cap.read()
    if not ret:
        print("✅ Video finished")
        break

    # ---------------- RESIZE VIDEO ----------------
    frame = cv2.resize(frame, (900, 600))

    # ---------------- FPS CALCULATION ----------------
    curr_time = time.time()
    fps = 1 / (curr_time - prev_time) if prev_time != 0 else 0
    prev_time = curr_time

    # ---------------- CAR DETECTION ----------------
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    cars = car_cascade.detectMultiScale(gray, 1.1, 3)

    # Draw boxes on cars
    for (x, y, w, h) in cars:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(frame, "Car", (x, y-5),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,0), 2)

    # ---------------- SHOW FPS ----------------
    cv2.putText(frame, f"FPS: {int(fps)}", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)

    # ---------------- SHOW WINDOW ----------------
    cv2.imshow("Traffic Detection", frame)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()
