import rclpy
from rclpy.node import Node
from kangjun_homework1_pkg.msg import KangjunTopic

class KangjunSubscriber(Node):
    def __init__(self):
        super().__init__('KangjunSubscriber')
        self.subscription = self.create_subscription(
            KangjunTopic,
            'KangjunTopic',
            self.listener_callback,
            10)
        self.subscription  

    def listener_callback(self, msg):
        self.get_logger().info(f'I heard: Str="{msg.data_str}", Int={msg.data_int}, Float={msg.data_float:.2f}')

def main(args=None):
    rclpy.init(args=args)
    kangjun_subscriber = KangjunSubscriber()
    rclpy.spin(kangjun_subscriber)
    kangjun_subscriber.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
