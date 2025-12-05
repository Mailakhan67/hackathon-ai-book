using ROS2;
using UnityEngine;
using sensor_msgs.msg;
using System.Linq;

public class UnityRaycastLidarPublisher : MonoBehaviour
{
    public string topicName = "scan";
    public float range = 10f;
    public int rays = 360;
    public float angleMin = -3.1415926535f; // -180 degrees in radians
    public float angleMax = 3.1415926535f;  // +180 degrees in radians
    public float angleIncrement;
    public float timeIncrement = 0f;
    public float scanTime = 0.1f;
    public float minRange = 0.1f;
    public float maxRange = 10f; // Must match 'range'
    public string frameId = "laser_frame";

    private ROS2UnityComponent ros2Unity;
    private ROS2Node ros2Node;
    private Publisher<LaserScan> lidarPublisher;
    private LaserScan laserScanMsg;
    private float lastScanTime;

    void Start()
    {
        ros2Unity = GetComponent<ROS2UnityComponent>();
        angleIncrement = (angleMax - angleMin) / rays;
        laserScanMsg = new LaserScan();
        laserScanMsg.header = new std_msgs.msg.Header();
        laserScanMsg.header.frame_id = frameId;
        laserScanMsg.angle_min = angleMin;
        laserScanMsg.angle_max = angleMax;
        laserScanMsg.angle_increment = angleIncrement;
        laserScanMsg.time_increment = timeIncrement;
        laserScanMsg.scan_time = scanTime;
        laserScanMsg.range_min = minRange;
        laserScanMsg.range_max = maxRange;
        laserScanMsg.ranges = new float[rays];
        laserScanMsg.intensities = new float[rays]; // Optional
    }

    void Update()
    {
        if (ros2Unity.Ok() && ros2Node == null)
        {
            ros2Node = ros2Unity.Create<ROS2Node>("unity_lidar_publisher_node");
            lidarPublisher = ros2Node.CreatePublisher<LaserScan>(topicName);
        }

        if (Time.time - lastScanTime > scanTime && ros2Node != null && lidarPublisher != null)
        {
            PerformScan();
            lastScanTime = Time.time;
        }
    }

    void PerformScan()
    {
        laserScanMsg.header.stamp = ros2Node.Time.Now; // Use ROS2 time
        
        for (int i = 0; i < rays; i++)
        {
            float angle = angleMin + i * angleIncrement;
            Vector3 direction = Quaternion.Euler(0, angle * Mathf.Rad2Deg, 0) * Vector3.forward;
            RaycastHit hit;

            if (Physics.Raycast(transform.position, transform.TransformDirection(direction), out hit, range))
            {
                laserScanMsg.ranges[i] = hit.distance;
                // laserScanMsg.intensities[i] = 1f; // Optional: set intensity
            }
            else
            {
                laserScanMsg.ranges[i] = float.PositiveInfinity; // No hit
            }
        }
        lidarPublisher.Publish(laserScanMsg);
    }
}
