import random
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class TempPublisher(Node):
    def __init__(self):
        super().__init__('temp_publisher')
        self.pub = self.create_publisher(Float32, 'temperature', 10)
        self.timer = self.create_timer(1.0, self.tick)

    def tick(self):
        msg = Float32()
        msg.data = 40.0 + random.uniform(-2.0, 2.0)
        self.pub.publish(msg)
        self.get_logger().info(f'Published: {msg.data:.2f}')


def main():
    rclpy.init()
    node = TempPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()