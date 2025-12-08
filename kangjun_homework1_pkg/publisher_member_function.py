import rclpy
from rclpy.node import Node
from kangjun_homework1_pkg.msg import KangjunTopic

class KangjunPublisher(Node):
    def __init__(self):
        super().__init__('KangjunPublisher')
        self.publisher_ = self.create_publisher(KangjunTopic, 'KangjunTopic', 10)
        timer_period = 0.5
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = KangjunTopic()
        msg.data_str = f'Hello ROS2 from Kangjun! Count: {self.i}'
        msg.data_int = self.i
        msg.data_float = float(self.i) * 0.1
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data_str}", Int: {msg.data_int}, Float: {msg.data_float:.2f}')
        self.i += 1

def main(args=None):
    rclpy.init(args=args)
    kangjun_publisher = KangjunPublisher()
    rclpy.spin(kangjun_publisher)
    kangjun_publisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
