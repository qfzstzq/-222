#!/usr/bin/env python3
import time
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class MoveRobot(Node):
    def __init__(self):
        super().__init__('move_robot')
        self.pub = self.create_publisher(Twist, '/red_standard_robot1/cmd_vel', 10)

    def move(self):
        msg = Twist()
        msg.linear.x = 0.3
        msg.angular.z = 0.2

        for _ in range(50):
            self.pub.publish(msg)
            time.sleep(0.1)

        msg.linear.x = 0.0
        msg.angular.z = 0.0
        self.pub.publish(msg)
        self.get_logger().info('Stopped!')

def main(args=None):
    rclpy.init(args=args)
    node = MoveRobot()
    node.move()
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
