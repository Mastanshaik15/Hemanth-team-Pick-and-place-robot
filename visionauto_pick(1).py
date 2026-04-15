import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2
import numpy as np
import subprocess
import time

class AutoPick(Node):

    def __init__(self):
        super().__init__('auto_pick')
        self.bridge = CvBridge()

        self.subscription = self.create_subscription(
            Image,
            '/d435i/color/image_raw',
            self.image_callback,
            10)

        self.object_detected = False

    def image_callback(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, 'bgr8')

        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

        # detect red object
        lower_red = np.array([0, 120, 70])
        upper_red = np.array([10, 255, 255])

        mask = cv2.inRange(hsv, lower_red, upper_red)

        contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

        if contours:
            c = max(contours, key=cv2.contourArea)
            area = cv2.contourArea(c)

            if area > 500:
                self.get_logger().info("Object detected!")
                self.object_detected = True
                self.execute_pick()
                rclpy.shutdown()

    def execute_pick(self):
        print("Executing Pick and Place")

        # HOME
        subprocess.run("""ros2 service call /move_to_joint_states so101_unified_bringup/srv/JointReq "{joints: {name: ['shoulder_pan','shoulder_lift','elbow_flex','wrist_flex','wrist_roll'], position: [0.0, -0.5, 0.5, 0.0, 0.0]}}" """, shell=True)
        time.sleep(2)

        # MOVE NEAR OBJECT
        subprocess.run("""ros2 service call /move_to_joint_states so101_unified_bringup/srv/JointReq "{joints: {name: ['shoulder_pan','shoulder_lift','elbow_flex','wrist_flex','wrist_roll'], position: [-0.2, -0.6, 0.8, 0.0, 0.0]}}" """, shell=True)
        time.sleep(2)

        # LOWER
        subprocess.run("""ros2 service call /move_to_joint_states so101_unified_bringup/srv/JointReq "{joints: {name: ['shoulder_pan','shoulder_lift','elbow_flex','wrist_flex','wrist_roll'], position: [-0.2, -0.8, 1.1, 0.0, 0.0]}}" """, shell=True)
        time.sleep(2)

        # CLOSE GRIPPER
        subprocess.run("""ros2 action send_goal /gripper_controller/gripper_cmd control_msgs/action/GripperCommand "{command: {position: 0.0, max_effort: 10.0}}" """, shell=True)
        time.sleep(2)

        # LIFT
        subprocess.run("""ros2 service call /move_to_joint_states so101_unified_bringup/srv/JointReq "{joints: {name: ['shoulder_pan','shoulder_lift','elbow_flex','wrist_flex','wrist_roll'], position: [-0.2, -0.5, 0.6, 0.0, 0.0]}}" """, shell=True)
        time.sleep(2)

        # MOVE TO PLACE
        subprocess.run("""ros2 service call /move_to_joint_states so101_unified_bringup/srv/JointReq "{joints: {name: ['shoulder_pan','shoulder_lift','elbow_flex','wrist_flex','wrist_roll'], position: [-0.1, -0.6, 0.8, 0.0, 0.0]}}" """, shell=True)
        time.sleep(2)

        # OPEN GRIPPER
        subprocess.run("""ros2 action send_goal /gripper_controller/gripper_cmd control_msgs/action/GripperCommand "{command: {position: 0.04, max_effort: 10.0}}" """, shell=True)


def main():
    rclpy.init()
    node = AutoPick()
    rclpy.spin(node)

if __name__ == '__main__':
    main()
