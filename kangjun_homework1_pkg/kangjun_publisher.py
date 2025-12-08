import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class KangjunPublisher(Node):
    def __init__(self):
        super().__init__('kangjun_publisher')
        self.publisher = self.create_publisher(String, 'kangjun_topic', 10)
        self.timer = self.create_timer(1.0, self.timer_callback)

    def timer_callback(self):
        msg = String()
        msg.data = "Hello, this is kangjun"
        self.publisher.publish(msg)
        self.get_logger().info(f"Publishing: {msg.data}")

def main(args=None):
    rclpy.init(args=args)
    node = KangjunPublisher()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
