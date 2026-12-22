"""壁に向かって前後に動く 1 次元ロボットのシミュレーター。

/cmd_vel（linear.x > 0 で壁に近づく）を受け取り、位置を積分して
ノイズ付きの距離を /distance に出す。
"""
import random

import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node
from robot_interfaces.msg import Distance


class Simulator(Node):
    def __init__(self):
        super().__init__('simulator')
        self.declare_parameter('initial_distance_m', 1.0)
        self.declare_parameter('noise_std_m', 0.005)
        self.declare_parameter('rate_hz', 50.0)

        self.distance = self.get_parameter('initial_distance_m').value
        self.noise_std = self.get_parameter('noise_std_m').value
        rate = self.get_parameter('rate_hz').value
        self.dt = 1.0 / rate
        self.velocity = 0.0  # 壁に近づく向きが正 [m/s]

        self.pub = self.create_publisher(Distance, 'distance', 10)
        self.sub = self.create_subscription(Twist, 'cmd_vel', self.on_cmd_vel, 10)
        self.timer = self.create_timer(self.dt, self.step)

    def on_cmd_vel(self, msg: Twist):
        self.velocity = msg.linear.x

    def step(self):
        self.distance = max(0.0, self.distance - self.velocity * self.dt)
        msg = Distance()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'distance_sensor'
        msg.distance_m = float(self.distance + random.gauss(0.0, self.noise_std))
        msg.noise_std_m = float(self.noise_std)
        self.pub.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = Simulator()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
