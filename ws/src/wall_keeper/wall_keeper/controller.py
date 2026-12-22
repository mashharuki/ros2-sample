"""壁から target_m の距離を保つ P 制御ノード。

/distance を受け取り、誤差に比例した速度を /cmd_vel に出す。
サービス /set_target で目標距離を実行中に変更できる。
"""
import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node
from rclpy.parameter import Parameter
from robot_interfaces.msg import Distance
from robot_interfaces.srv import SetTarget


class Controller(Node):
    def __init__(self):
        super().__init__('controller')
        self.declare_parameter('target_m', 0.20)
        self.declare_parameter('kp', 1.5)
        self.declare_parameter('max_speed_mps', 0.3)

        self.pub = self.create_publisher(Twist, 'cmd_vel', 10)
        self.sub = self.create_subscription(Distance, 'distance', self.on_distance, 10)
        self.srv = self.create_service(SetTarget, 'set_target', self.on_set_target)

    def on_distance(self, msg: Distance):
        target = self.get_parameter('target_m').value
        kp = self.get_parameter('kp').value
        limit = self.get_parameter('max_speed_mps').value

        error = msg.distance_m - target  # 正なら遠すぎる → 近づく
        speed = max(-limit, min(limit, kp * error))

        cmd = Twist()
        cmd.linear.x = float(speed)
        self.pub.publish(cmd)

    def on_set_target(self, request, response):
        if request.target_m <= 0.0:
            response.success = False
            response.message = 'target_m は正の値にしてください'
            return response
        self.set_parameters([Parameter('target_m', value=float(request.target_m))])
        response.success = True
        response.message = f'目標距離を {request.target_m:.2f} m に変更しました'
        self.get_logger().info(response.message)
        return response


def main(args=None):
    rclpy.init(args=args)
    node = Controller()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
