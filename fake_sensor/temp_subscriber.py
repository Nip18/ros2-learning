import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class TempSubscriber(Node):
    def __init__(self):
        super().__init__('temp_subscriber')
        self.create_subscription(Float32, 'temperature', self.callback, 10)

    def callback(self, msg):
        status = 'WARNING' if msg.data > 41.5 else 'OK'
        self.get_logger().info(f'Temp {msg.data:.2f} -> {status}')


def main():
    rclpy.init()
    node = TempSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()