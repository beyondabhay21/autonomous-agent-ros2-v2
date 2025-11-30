import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
from carla_msgs.msg import CarlaEgoVehicleControl

class ControlNode(Node):
    def __init__(self):
        super().__init__('control_node')
        self.subscription = self.create_subscription(
            Float32, 'steering_angle', self.steer_callback, 10)
        self.publisher = self.create_publisher(
            CarlaEgoVehicleControl, '/carla/ego_vehicle/vehicle_control_cmd', 10)

    def steer_callback(self, msg):
        ctrl = CarlaEgoVehicleControl()
        ctrl.throttle = 0.3
        ctrl.steer = float(msg.data)
        ctrl.brake = 0.0
        self.publisher.publish(ctrl)

rclpy.init(); rclpy.spin(ControlNode()); rclpy.shutdown()