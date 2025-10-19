# TurtleSim Autonomous Navigation (ROS 2 Python)

This mini-project uses ROS 2 (Python) to make the TurtleSim turtle move autonomously toward random goals while avoiding walls. It runs entirely on a laptop, without any hardware.

---

## Prerequisites

- ROS 2 Jazzy installed
- Python 3
- TurtleSim package installed:

```bash
sudo apt install ros-jazzy-turtlesim
Workspace and Package Setup
1. Create a new workspace
bash
Copy code
cd ~
mkdir -p turtle_ws/src
cd turtle_ws/src
2. Create a new package
bash
Copy code
ros2 pkg create --build-type ament_python turtle_auto_nav --dependencies rclpy geometry_msgs turtlesim
This creates:

arduino
Copy code
turtle_ws/src/turtle_auto_nav/
├─ package.xml
├─ setup.py
└─ turtle_auto_nav/
   └─ __init__.py
3. Add the Python node
bash
Copy code
cd ~/turtle_ws/src/turtle_auto_nav/turtle_auto_nav
touch auto_nav.py
chmod +x auto_nav.py
touch __init__.py
Paste the following code into auto_nav.py:

python
Copy code
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
import math
import random

class TurtleAutoNav(Node):
    def __init__(self):
        super().__init__('turtle_auto_nav')
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.sub = self.create_subscription(Pose, '/turtle1/pose', self.pose_callback, 10)
        self.pose = Pose()
        self.goal_x = random.uniform(1, 10)
        self.goal_y = random.uniform(1, 10)
        self.get_logger().info(f'Goal set to x={self.goal_x:.2f}, y={self.goal_y:.2f}')
        self.timer = self.create_timer(0.1, self.move_turtle)

    def pose_callback(self, msg):
        self.pose = msg

    def move_turtle(self):
        msg = Twist()
        if self.pose.x < 1 or self.pose.x > 10 or self.pose.y < 1 or self.pose.y > 10:
            msg.linear.x = -1.0
            msg.angular.z = 2.0
        else:
            angle_to_goal = math.atan2(self.goal_y - self.pose.y, self.goal_x - self.pose.x)
            angle_diff = angle_to_goal - self.pose.theta
            msg.linear.x = 2.0
            msg.angular.z = 4.0 * angle_diff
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
4. Fix setup.py and package.xml
setup.py
Make sure entry_points is set correctly:

python
Copy code
entry_points={
    'console_scripts': [
        'auto_nav = turtle_auto_nav.auto_nav:main',
    ],
},
package.xml
Include:

xml
Copy code
<buildtool_depend>ament_python</buildtool_depend>
<depend>rclpy</depend>
<depend>geometry_msgs</depend>
<depend>turtlesim</depend>
<export>
  <build_type>ament_python</build_type>
</export>
These fixes prevent “No executable found” errors when running the node.

5. Build the workspace
bash
Copy code
cd ~/turtle_ws
colcon build --symlink-install
source install/setup.bash
colcon list  # Should show turtle_auto_nav
6. Run TurtleSim and the autonomous node
In one terminal:

bash
Copy code
ros2 run turtlesim turtlesim_node
In another terminal:

bash
Copy code
source ~/turtle_ws/install/setup.bash
ros2 run turtle_auto_nav auto_nav
The turtle moves toward random goals and avoids walls.

Logs show goal coordinates and goal completion messages.

