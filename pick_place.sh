#!/bin/bash

source /opt/ros/humble/setup.bash
source ~/so101_ws/install/setup.bash

echo "Moving to pre-grasp..."
ros2 service call /move_to_joint_states so101_unified_bringup/srv/JointReq "{joints: {name: ['shoulder_pan','shoulder_lift','elbow_flex','wrist_flex','wrist_roll'], position: [-0.20, 0.30, -0.10, 1.20, -1.60]}}"

sleep 2

echo "Moving to grasp..."
ros2 service call /move_to_joint_states so101_unified_bringup/srv/JointReq "{joints: {name: ['shoulder_pan','shoulder_lift','elbow_flex','wrist_flex','wrist_roll'], position: [-0.26, 0.38, -0.14, 1.43, -1.67]}}"

sleep 2

echo "Closing gripper..."
ros2 service call /move_to_joint_states so101_unified_bringup/srv/JointReq "{joints: {name: ['gripper'], position: [0.0]}}"

sleep 2

echo "Lifting..."
ros2 service call /move_to_joint_states so101_unified_bringup/srv/JointReq "{joints: {name: ['shoulder_pan','shoulder_lift','elbow_flex','wrist_flex','wrist_roll'], position: [-0.26, 0.10, 0.10, 1.20, -1.67]}}"

sleep 2

echo "Placing..."
ros2 service call /move_to_joint_states so101_unified_bringup/srv/JointReq "{joints: {name: ['shoulder_pan','shoulder_lift','elbow_flex','wrist_flex','wrist_roll'], position: [0.30, 0.20, 0.20, 1.00, 0.0]}}"

sleep 2

echo "Opening gripper..."
ros2 service call /move_to_joint_states so101_unified_bringup/srv/JointReq "{joints: {name: ['gripper'], position: [0.04]}}"
