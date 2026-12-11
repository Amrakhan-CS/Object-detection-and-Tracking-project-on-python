"""import cv2
import mediapipe as mp

#mediapipe pose tool
mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils

#open your video
cap = cv2.videocapture("video.mp4")
 # start the pose
with mp_pose.pose(min_detection_confidence=0.5, min_tracking_confidence=0.5) as pose:
    while cap.isOpened():
      success, frame = cap.read()
      if not success:
        print("video is finished.")
        break
      # change the color for mediapipe
      image = cv2.cvtcolor(frame, cv2.COLOR_BGR2RGB)
      image.flags.writeable = False
      # search the pose
      results = pose.process(image)
  
  
      image.flags.writeable = True
      image = cv2.cvtcolor(image , cv2.COLOR_RGB2BGR)

      #body 
      if results.pose_landmarks:
       mp_drawing.draw_landmarks(image, results.pose_landmarks, mp_pose.POSE_CONNECTIONS)

      #write on the screen 
      cv2.putText(image, "pose detected!", (20, 40),cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0),2)

      # watch video
      cv2.imshow("Task 4 - Human Pose Estimation", image)

      #by entering q its going to off
      if cv2.waitkey(10)& 0xFF == ord('q'):
       break

    cap.release()
    cv2.destroyAllwindow()
 """





"""import cv2
from ultralytics import YOLO

# pose model
model = YOLO("yolo11n-pose.pt")

cap = cv2.VideoCapture(0)

while cap.isOpened():
    success, frame = cap.read()
    if not success:
       # print("video is finished.")
        break

    results = model(frame)

    # pose draw karna
    image = results[0].plot()

    cv2.imshow("Pose Detection", image)

    if cv2.waitKey(10) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()"""
import cv2
from ultralytics import YOLO

model = YOLO("yolo11n-pose.pt")

image = cv2.imread("pic.jpg")
results = model(image)
result_image = results[0].plot()

# result ko save karo taake window na bhi khule to photo mil jaye
cv2.imwrite(r"D:\python programs\result.jpg", result_image)
print("its done! result.jpg is save")

cv2.imshow("Pose Detection", result_image)
cv2.waitKey(0)
cv2.destroyAllWindows()