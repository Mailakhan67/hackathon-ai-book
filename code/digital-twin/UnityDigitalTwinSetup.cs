using ROS2;
using UnityEngine;
using geometry_msgs.msg;
using std_msgs.msg;

public class UnityDigitalTwinSetup : MonoBehaviour
{
    public string nodeName = "unity_digital_twin_node";
    public string heartbeatTopic = "unity_heartbeat";
    public string commandTopic = "robot_command";

    private ROS2UnityComponent ros2Unity;
    private ROS2Node ros2Node;
    private Publisher<String> heartbeatPublisher;
    private Subscription<Twist> commandSubscriber;
    private float heartbeatInterval = 1.0f; // seconds
    private float lastHeartbeatTime;

    void Start()
    {
        ros2Unity = GetComponent<ROS2UnityComponent>();
        if (ros2Unity == null)
        {
            Debug.LogError("ROS2UnityComponent not found! Please add it to the GameObject.");
            enabled = false; // Disable this script if ROS2UnityComponent is missing
            return;
        }
    }

    void Update()
    {
        if (ros2Unity.Ok() && ros2Node == null)
        {
            InitializeROS2Node();
        }

        if (ros2Node != null)
        {
            SendHeartbeat();
        }
    }

    void InitializeROS2Node()
    {
        ros2Node = ros2Unity.Create<ROS2Node>(nodeName);
        if (ros2Node != null)
        {
            Debug.Log($"ROS2 Node '{nodeName}' initialized.");

            // Create a publisher for a heartbeat message
            heartbeatPublisher = ros2Node.CreatePublisher<String>(heartbeatTopic);
            Debug.Log($"Heartbeat publisher created for topic: '{heartbeatTopic}'");

            // Create a subscriber for robot commands (e.g., Twist messages)
            commandSubscriber = ros2Node.CreateSubscription<Twist>(
                commandTopic, msg => OnRobotCommandReceived(msg));
            Debug.Log($"Command subscriber created for topic: '{commandTopic}'");
        }
    }

    void SendHeartbeat()
    {
        if (Time.time - lastHeartbeatTime > heartbeatInterval)
        {
            String heartbeatMsg = new String();
            heartbeatMsg.data = $"Unity Digital Twin Node '{nodeName}' is alive at {Time.time}";
            heartbeatPublisher.Publish(heartbeatMsg);
            Debug.Log($"Published heartbeat: {heartbeatMsg.data}");
            lastHeartbeatTime = Time.time;
        }
    }

    void OnRobotCommandReceived(Twist msg)
    {
        // This is where you would process incoming Twist commands
        // For example, apply movement to a robot GameObject
        Debug.Log($"Received robot command (Twist): Linear.x={msg.linear.x}, Angular.z={msg.angular.z}");
        // Example: Apply to a mock robot in Unity
        // transform.Translate(Vector3.forward * (float)msg.linear.x * Time.deltaTime);
        // transform.Rotate(Vector3.up, (float)msg.angular.z * Time.deltaTime);
    }

    void OnDestroy()
    {
        if (ros2Node != null)
        {
            ros2Node.Dispose();
            Debug.Log($"ROS2 Node '{nodeName}' disposed.");
        }
    }
}
