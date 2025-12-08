import cv2

path = r"C:\Users\HP\OneDrive\Desktop\IMAGE  AND VIDEO FOR PROJECT\traffic_output.mp4"
cap = cv2.VideoCapture(path)

print("Opened:", cap.isOpened())

while True:
    ret, frame = cap.read()
    print("Frame:", ret)

    if not ret:
        break

    cv2.imshow("Test Video", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
