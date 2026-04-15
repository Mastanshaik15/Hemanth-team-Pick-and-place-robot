import cv2
import numpy as np
import os
import time

def move_robot(joints):
    cmd = f"""ros2 service call /move_to_joint_states so101_unified_bringup/srv/JointReq "{{joints: {{name: ['shoulder_pan','shoulder_lift','elbow_flex','wrist_flex','wrist_roll'], position: {joints}}}}}" """
    os.system(cmd)
    time.sleep(2)

def control_gripper(val):
    cmd = f"""ros2 service call /move_to_joint_states so101_unified_bringup/srv/JointReq "{{joints: {{name: ['gripper'], position: [{val}]}}}}" """
    os.system(cmd)
    time.sleep(2)

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Detect RED object
    lower = np.array([0,120,70])
    upper = np.array([10,255,255])
    mask = cv2.inRange(hsv, lower, upper)

    contours,_ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    for cnt in contours:
        if cv2.contourArea(cnt) > 1000:
            x,y,w,h = cv2.boundingRect(cnt)

            cx = x + w//2
            cy = y + h//2

            print("Detected:", cx, cy)

            # 🔥 SIMPLE MAPPING (TUNE THIS)
            shoulder_pan = (cx - 320) / 1000
            lift = 0.25

            # MOVE ABOVE OBJECT
            move_robot([shoulder_pan, lift, 0.0, 1.57, -1.57])

            # GO DOWN
            move_robot([shoulder_pan, 0.45, -0.2, 1.57, -1.57])

            # CLOSE
            control_gripper(-0.01)

            # LIFT
            move_robot([shoulder_pan, 0.20, 0.1, 1.57, -1.57])

            # PLACE
            move_robot([-0.3, 0.20, 0.2, 1.2, 0.0])

            # OPEN
            control_gripper(0.04)

            break

    cv2.imshow("camera", frame)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()
