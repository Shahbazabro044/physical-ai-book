---
sidebar_position: 1
title: Introduction to ROS 2
description: Learn the fundamentals of Robot Operating System 2
keywords: [ros2, robotics, middleware, distributed systems]
---

# Introduction to ROS 2

**Estimated Time**: 45 minutes | **Difficulty**: Beginner

## What is ROS 2?

ROS 2 (Robot Operating System 2) is an open-source robotics middleware that provides tools, libraries, and conventions for building robot applications. Despite its name, ROS 2 is not an operating system—it's a framework that sits on top of your OS and provides:

- **Communication Infrastructure**: Publish/subscribe and request/response patterns
- **Hardware Abstraction**: Unified interfaces for sensors and actuators
- **Package Management**: Reusable software components
- **Simulation Integration**: Seamless connection to Gazebo and other simulators

## Why ROS 2?

ROS 2 was designed from the ground up to address the limitations of ROS 1:

| Feature | ROS 1 | ROS 2 |
|---------|-------|-------|
| Real-time Support | Limited | Built-in with DDS |
| Security | None | DDS Security |
| Multi-robot | Difficult | Native support |
| Embedded Systems | Not supported | Supported |
| Windows/macOS | Limited | Full support |

## Key Concepts

### Nodes
A node is the fundamental unit of computation in ROS 2. Each node is responsible for a specific task:

```python
import rclpy
from rclpy.node import Node

class MinimalNode(Node):
    def __init__(self):
        super().__init__('minimal_node')
        self.get_logger().info('Hello from ROS 2!')

def main():
    rclpy.init()
    node = MinimalNode()
    rclpy.spin(node)
    rclpy.shutdown()
```

### Topics
Topics enable asynchronous communication between nodes using a publish/subscribe pattern:

```mermaid
graph LR
    A[Camera Node] -->|/image| B[Perception Node]
    A -->|/image| C[Recording Node]
```

### Services
Services provide synchronous request/response communication:

```mermaid
sequenceDiagram
    Client->>Server: Request
    Server-->>Client: Response
```

### Actions
Actions are for long-running tasks with feedback:

```mermaid
sequenceDiagram
    Client->>Server: Goal
    Server-->>Client: Feedback
    Server-->>Client: Feedback
    Server-->>Client: Result
```

## Setting Up Your Environment

### Installation (Ubuntu 22.04)

```bash
# Add ROS 2 repository
sudo apt update && sudo apt install curl -y
sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key -o /usr/share/keyrings/ros-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu $(. /etc/os-release && echo $UBUNTU_CODENAME) main" | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null

# Install ROS 2 Humble
sudo apt update
sudo apt install ros-humble-desktop -y

# Source the setup script
source /opt/ros/humble/setup.bash
```

### Verify Installation

```bash
ros2 run demo_nodes_cpp talker
# In another terminal
ros2 run demo_nodes_py listener
```

## Your First ROS 2 Package

Let's create a simple publisher-subscriber system:

### 1. Create a Workspace

```bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src
ros2 pkg create --build-type ament_python my_first_package
```

### 2. Write a Publisher

```python
# my_first_package/my_first_package/publisher.py
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MinimalPublisher(Node):
    def __init__(self):
        super().__init__('minimal_publisher')
        self.publisher_ = self.create_publisher(String, 'topic', 10)
        self.timer = self.create_timer(0.5, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = String()
        msg.data = f'Hello World: {self.i}'
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data}"')
        self.i += 1
```

### 3. Build and Run

```bash
cd ~/ros2_ws
colcon build
source install/setup.bash
ros2 run my_first_package publisher
```

## Practice Exercise

**Task**: Create a subscriber node that listens to the `/topic` topic and logs the received messages.

<details>
<summary>Solution</summary>

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MinimalSubscriber(Node):
    def __init__(self):
        super().__init__('minimal_subscriber')
        self.subscription = self.create_subscription(
            String,
            'topic',
            self.listener_callback,
            10)

    def listener_callback(self, msg):
        self.get_logger().info(f'I heard: "{msg.data}"')

def main():
    rclpy.init()
    node = MinimalSubscriber()
    rclpy.spin(node)
    rclpy.shutdown()
```

</details>

## Summary

In this chapter, you learned:
- ✅ What ROS 2 is and why it's important for robotics
- ✅ Key concepts: Nodes, Topics, Services, and Actions
- ✅ How to set up a ROS 2 development environment
- ✅ How to create your first ROS 2 package

## Next Steps

In the next chapter, we'll dive deeper into **ROS 2 Nodes** and learn how to create more complex node architectures with lifecycle management.

---

**Need help?** Click the **Ask AI** button to get instant answers about ROS 2 concepts!
