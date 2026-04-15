import os
import time

def run(cmd, delay=2):
    print("\nRunning:", cmd)
    os.system(cmd)
    time.sleep(delay)

# STEP 1 — HOME POSITION
run("""ros2 service call /move_to_joint_states so101_unified_bringup/srv/JointReq "{
joints: {
name: ['shoulder_pan','shoulder_lift','elbow_flex','wrist_flex','wrist_roll'],
position: [0.0, -0.5, 0.5, 0.0, 0.0]
}
}" """)

# STEP 2 — MOVE ABOVE OBJECT
run("""ros2 service call /move_to_joint_states so101_unified_bringup/srv/JointReq "{
joints: {
name: ['shoulder_pan','shoulder_lift','elbow_flex','wrist_flex','wrist_roll'],
position: [0.23, 0.20, 0.00, 1.57, -1.57]
}
}" """)

# STEP 3 — GO DOWN
run("""ros2 service call /move_to_joint_states so101_unified_bringup/srv/JointReq "{
joints: {
name: ['shoulder_pan','shoulder_lift','elbow_flex','wrist_flex','wrist_roll'],
position: [0.23, 0.45, -0.20, 1.57, -1.57]
}
}" """)

# STEP 4 — CLOSE GRIPPER
run("""ros2 service call /move_to_joint_states so101_unified_bringup/srv/JointReq "{
joints: {
name: ['gripper'],
position: [-0.015]
}
}" """)

# STEP 5 — LIFT
run("""ros2 service call /move_to_joint_states so101_unified_bringup/srv/JointReq "{
joints: {
name: ['shoulder_pan','shoulder_lift','elbow_flex','wrist_flex','wrist_roll'],
position: [0.23, 0.20, 0.10, 1.57, -1.57]
}
}" """)

# STEP 6 — MOVE TO PLACE LOCATION
run("""ros2 service call /move_to_joint_states so101_unified_bringup/srv/JointReq "{
joints: {
name: ['shoulder_pan','shoulder_lift','elbow_flex','wrist_flex','wrist_roll'],
position: [-0.30, 0.20, 0.20, 1.20, 0.0]
}
}" """)

# STEP 7 — OPEN GRIPPER
run("""ros2 service call /move_to_joint_states so101_unified_bringup/srv/JointReq "{
joints: {
name: ['gripper'],
position: [0.04]
}
}" """)

print("\n✅ AUTO PICK & PLACE COMPLETED")
