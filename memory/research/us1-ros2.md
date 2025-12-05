# Research Findings: ROS 2 Concepts (US1)

This document summarizes key research findings related to ROS 2 concepts, serving as foundational material for the "ROS 2 - Robotics Operating System Fundamentals" chapter.

## I. Core ROS 2 Concepts

### 1. Middleware
*   **Definition**: ROS 2 utilizes a Data Distribution Service (DDS) for its middleware. DDS is a decentralized, data-centric publish/subscribe messaging framework.
*   **Key Features**: Real-time communication, Quality of Service (QoS) policies (reliability, durability, latency, liveliness), discovery.
*   **References**:
    *   [ROS 2 Design: DDS](https://design.ros2.org/articles/dds_adaption.html)
    *   [DDS Specification](https://www.omg.org/spec/DDS/)

### 2. Nodes
*   **Definition**: An executable process that performs computations (e.g., a camera driver, a controller).
*   **Characteristics**: Nodes are isolated units of computation. Multiple nodes can run concurrently and communicate with each other.
*   **References**:
    *   [ROS 2 Concepts: Nodes](https://docs.ros.org/en/humble/Concepts/Basic/Concepts-Nodes.html)

### 3. Topics
*   **Definition**: A named bus over which nodes exchange messages (data streams). Nodes publish messages to a topic or subscribe to receive messages from a topic.
*   **Messaging**: Messages are strongly typed data structures.
*   **References**:
    *   [ROS 2 Concepts: Topics](https://docs.ros.org/en/humble/Concepts/Basic/Concepts-Topics.html)

### 4. Services
*   **Definition**: A request/reply communication mechanism. A node (service server) offers a service, and other nodes (service clients) can call this service to request a response.
*   **Use Case**: For requests that need a direct response, unlike asynchronous topic communication.
*   **References**:
    *   [ROS 2 Concepts: Services](https://docs.ros.org/en/humble/Concepts/Basic/Concepts-Services.html)

### 5. Actions
*   **Definition**: A long-running, goal-oriented communication mechanism, offering feedback and the ability to preempt (cancel) a goal.
*   **Components**: Goal, Result, Feedback.
*   **Use Case**: For tasks like navigating a robot to a destination, where intermediate feedback is useful and the task might take a long time.
*   **References**:
    *   [ROS 2 Concepts: Actions](https://docs.ros.org/en/humble/Concepts/Basic/Concepts-Actions.html)

### 6. URDF (Unified Robot Description Format)
*   **Definition**: An XML format for describing robots, including their kinematic and dynamic properties, visual appearance, and collision models.
*   **Use Case**: Used in simulation environments (Gazebo, RViz) to represent the robot.
*   **References**:
    *   [ROS 2 Tutorials: URDF](https://docs.ros.org/en/humble/Tutorials/Intermediate/URDF/Build-A-Basic-Mobile-Robot-URDF.html)

### 7. Python Integration (rclpy)
*   **Definition**: `rclpy` is the Python client library for ROS 2, providing an interface to interact with ROS 2 concepts (nodes, topics, services, actions).
*   **Features**: Enables writing ROS 2 applications using Python, simplifying development due to Python's ease of use and rich ecosystem.
*   **References**:
    *   [ROS 2 Tutorials: Writing a simple publisher and subscriber (Python)](https://docs.ros.org/en/humble/Tutorials/Beginner-Client-Libraries/Writing-A-Simple-Py-Publisher-And-Subscriber.html)
    *   [ROS 2 Tutorials: Writing a simple service and client (Python)](https://docs.ros.org/en/humble/Tutorials/Beginner-Client-Libraries/Writing-A-Simple-Py-Service-And-Client.html)

## II. External References & Tutorials

*   **Official ROS 2 Documentation**: [docs.ros.org](https://docs.ros.org/en/humble/index.html)
*   **The Construct ROS 2 Courses**: Comprehensive online courses for hands-on learning. [robotigniteacademy.com](https://www.robotigniteacademy.com/)
*   **Articulated Robotics Blog**: Tutorials and insights on ROS 2 and robotics. [articulatedrobotics.xyz](https://articulatedrobotics.xyz/)
