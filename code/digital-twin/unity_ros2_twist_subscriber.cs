using ROS2;
using UnityEngine;

public class UnityROS2TwistSubscriber : MonoBehaviour
{
    public string topicName = "cmd_vel";
    public float linearSpeedFactor = 1.0f;
    public float angularSpeedFactor = 1.0f;

    private ROS2UnityComponent ros2Unity;
    private ROS2Node ros2Node;
    private Publisher<geometry_msgs.msg.Twist> twistPublisher; // Example of publishing
    private Subscription<geometry_msgs.msg.Twist> twistSubscription; // Example of subscribing

    void Start()
    {
        ros2Unity = GetComponent<ROS2UnityComponent>();
    }

    void Update()
    {
        if (ros2Unity.Ok() && ros2Node == null)
        {
            ros2Node = ros2Unity.Create<ROS2Node>("unity_twist_subscriber_node");
            
            // Example: Subscribe to cmd_vel
            twistSubscription = ros2Node.CreateSubscription<geometry_msgs.msg.Twist>(
                topicName, msg => RosTwistReceived(msg));

            // Example: Publish some data (if needed, e.g., odometry)
            twistPublisher = ros2Node.CreatePublisher<geometry_msgs.msg.Twist>("unity_odometry_topic");
        }
    }

    void RosTwistReceived(geometry_msgs.msg.Twist msg)
    {
        // Apply linear speed
        transform.Translate(Vector3.forward * (float)msg.linear.x * linearSpeedFactor * Time.deltaTime);
        
        // Apply angular speed
        transform.Rotate(Vector3.up, (float)msg.angular.z * angularSpeedFactor * Time.deltaTime);

        Debug.Log($"Received Twist: Linear X={msg.linear.x}, Angular Z={msg.angular.z}");
    }
}
