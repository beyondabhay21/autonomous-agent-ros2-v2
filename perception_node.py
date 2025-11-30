import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2
import numpy as np

class PerceptionNode(Node):
    def __init__(self):
        super().__init__('perception_node')
        self.bridge = CvBridge()
        self.subscription = self.create_subscription(
            Image,
            '/carla/ego_vehicle/camera/rgb/front/image',
            self.callback,
            10)
        self.publisher = self.create_publisher(Image, 'processed_image', 10)

    def callback(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, "bgr8")
        frame = cv2.resize(frame, (160, 120))
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        frame = cv2.GaussianBlur(frame, (5, 5), 0)
        processed_msg = self.bridge.cv2_to_imgmsg(frame, "mono8")
        self.publisher.publish(processed_msg)

rclpy.init()
rclpy.spin(PerceptionNode())
rclpy.shutdown()