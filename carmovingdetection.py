import cv2

# ---------------- VIDEO PATH ----------------
cap = cv2.VideoCapture(r"C:\Users\mayur\Downloads\los_angeles.mp4")

# Check if video opened successfully
if not cap.isOpened():
    print("❌ Error: Video open nahi hua. Path check karo.")
    exit()

# ---------------- BACKGROUND SUBTRACTOR ----------------
object_detector = cv2.createBackgroundSubtractorMOG2(history=100, varThreshold=40)

while True:
    ret, frame = cap.read()
    if not ret:
        print("✅ Video finished")
        break

    # ---------------- APPLY BACKGROUND SUBTRACTION ----------------
    mask = object_detector.apply(frame)

    # ---------------- SHOW WINDOWS ----------------
    cv2.imshow("Frame", frame)
    cv2.imshow("Mask", mask)

    # ESC key to exit
    if cv2.waitKey(30) == 27:
        break

cap.release()
cv2.destroyAllWindows()
