import cv2

cap = cv2.VideoCapture(r"C:\Users\mayur\Downloads\los_angeles.mp4")

if not cap.isOpened():
    print("❌ Video open nahi hua")
    exit()

while True:
    ret, frame = cap.read()

    if not ret:
        print("Video finished")
        break

    cv2.imshow('Frame', frame)

    key = cv2.waitKey(30)
    if key == 27:   # ESC key
        break

cap.release()
cv2.destroyAllWindows()
