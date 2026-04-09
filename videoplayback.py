import cv2

# Video path (tumhari file)
cap = cv2.VideoCapture(r"C:\Users\mayur\Downloads\los_angeles.mp4")

# Check video open hua ya nahi
if not cap.isOpened():
    print("❌ Video open nahi hua. Path check karo.")
    exit()

while True:
    ret, frame = cap.read()

    # Video khatam ho gaya
    if not ret:
        print("✅ Video finished")
        break

    cv2.imshow("Frame", frame)

    # ESC press karne par close
    if cv2.waitKey(30) == 27:
        break

cap.release()
cv2.destroyAllWindows()
