import rclpy
from rclpy.node import Node
from gazebo_msgs.msg import ModelState
from gazebo_msgs.srv import SetEntityState
from geometry_msgs.msg import Pose

class AttachNode(Node):
    def __init__(self):
        super().__init__('attach_node')
        self.cli = self.create_client(SetEntityState, '/set_entity_state')

    def attach(self):
        req = SetEntityState.Request()
        req.state.name = 'red_box'

        # Fake attach position (tune this)
        req.state.pose.position.x = 0.23
        req.state.pose.position.y = 0.0
        req.state.pose.position.z = 0.3
        req.state.pose.orientation.w = 1.0

        self.cli.call_async(req)

rclpy.init()
node = AttachNode()

while True:
    node.attach()
