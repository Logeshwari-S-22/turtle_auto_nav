import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
import math
import random

class TurtleAutoNav(Node):
    def __init__(self):
        super().__init__('turtle_auto_nav')
        # Publisher to move turtle
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        # Subscriber to get turtle position
        self.sub = self.create_subscription(Pose, '/turtle1/pose', self.pose_callback, 10)
        self.pose = Pose()
        # Set a random goal
        self.goal_x = random.uniform(1, 10)
        self.goal_y = random.uniform(1, 10)
        self.get_logger().info(f'Goal set to x={self.goal_x:.2f}, y={self.goal_y:.2f}')
        # Timer to call movement periodically
        self.timer = self.create_timer(0.1, self.move_turtle)

    def pose_callback(self, msg):
        self.pose = msg

    def move_turtle(self):
        msg = Twist()
        # Simple obstacle avoidance (walls)
        if self.pose.x < 1 or self.pose.x > 10 or self.pose.y < 1 or self.pose.y > 10:
            msg.linear.x = -1.0
            msg.angular.z = 2.0
        else:
            # Move toward goal
            angle_to_goal = math.atan2(self.goal_y - self.pose.y, self.goal_x - self.pose.x)
            angle_diff = angle_to_goal - self.pose.theta
            msg.linear.x = 2.0
            msg.angular.z = 4.0 * angle_diff

            # Check if goal reached
            distance = math.sqrt((self.goal_x - self.pose.x)**2 + (self.goal_y - self.pose.y)**2)
            if distance < 0.5:
                self.get_logger().info('Goal reached! Setting new goal...')
                self.goal_x = random.uniform(1, 10)
                self.goal_y = random.uniform(1, 10)
                self.get_logger().info(f'New goal: x={self.goal_x:.2f}, y={self.goal_y:.2f}')
        self.pub.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = TurtleAutoNav()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
