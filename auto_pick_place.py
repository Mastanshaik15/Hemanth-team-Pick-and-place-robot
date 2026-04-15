import os
import time

def run(cmd):
    os.system(cmd)
    time.sleep(2)

# Move to pick
run("ros2 service call /move_to_joint_states so101_unified_bringup/srv/JointReq \"{joints:{name:['shoulder_pan','shoulder_lift','elbow_flex','wrist_flex','wrist_roll'],position:[0.23,0.45,-0.20,1.55,-1.57]}}\"")

# Close
run("ros2 service call /move_to_joint_states so101_unified_bringup/srv/JointReq \"{joints:{name:['gripper'],position:[-0.015]}}\"")

# Lift
run("ros2 service call /move_to_joint_states so101_unified_bringup/srv/JointReq \"{joints:{name:['shoulder_pan','shoulder_lift','elbow_flex','wrist_flex','wrist_roll'],position:[0.23,0.20,0.10,1.30,-1.57]}}\"")

# Move to place
run("ros2 service call /move_to_joint_states so101_unified_bringup/srv/JointReq \"{joints:{name:['shoulder_pan','shoulder_lift','elbow_flex','wrist_flex','wrist_roll'],position:[-0.30,0.20,0.20,1.20,0.0]}}\"")

# Open
run("ros2 service call /move_to_joint_states so101_unified_bringup/srv/JointReq \"{joints:{name:['gripper'],position:[0.04]}}\"")
