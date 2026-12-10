# agv_ros2

A small differential-drive AGV designed in Fusion and simulated in Gazebo with ROS 2 Jazzy. It has a 360° LiDAR and an IMU, and drives with `ros2_control` and keyboard teleop.

**Status: simulation working.**

## Demo


https://github.com/user-attachments/assets/553bb09f-d1c5-4be3-b08f-5ea674ea7429


*Teleop in Gazebo and RViz.*


## The robot

| Part | Detail |
|---|---|
| Chassis | 0.60 × 0.40 × 0.15 m |
| Drive wheels | Two, Ø 0.20 m, 0.46 m apart (centre to centre), continuous joints |
| Caster | Frictionless ball, radius 0.05 m |
| LiDAR | 360°, 0.05 to 30 m, 10 Hz, 3200 samples per turn, set from the Slamtec RPLIDAR S2 datasheet. The 1 cm noise value is my own assumption. |
| IMU | 100 Hz, no noise model |
| Masses | Set by hand (chassis 15 kg, wheels 1 kg each). The Fusion export gave unrealistic values, see below. |

## Topics

| Topic | Type | Use |
|---|---|---|
| `/diff_drive_controller/cmd_vel` | `TwistStamped` | Drive commands |
| `/diff_drive_controller/odom` | `Odometry` | Wheel odometry |
| `/scan` | `LaserScan` | LiDAR |
| `/imu` | `Imu` | IMU |

TF tree: `odom` → `base_footprint` → `base_link` → the other links.

## Requirements

- Ubuntu 24.04, ROS 2 Jazzy, Gazebo (Harmonic, via `ros_gz`)
- `gz_ros2_control`, `ros2_controllers`, `teleop_twist_keyboard`, `xacro`, `robot_state_publisher`, `joint_state_publisher_gui`, `rviz2`, `ros_gz_sim`, `ros_gz_bridge`

```bash
sudo apt install ros-jazzy-gz-ros2-control ros-jazzy-ros2-controllers \
  ros-jazzy-teleop-twist-keyboard ros-jazzy-ros-gz-sim ros-jazzy-ros-gz-bridge \
  ros-jazzy-xacro ros-jazzy-joint-state-publisher-gui ros-jazzy-rviz2
```

## Build and run

```bash
cd ~/Robotics/agv_ws
colcon build --symlink-install
source install/setup.bash
ros2 launch agv_description gazebo.launch.py
```

Press play in Gazebo if it starts paused. In a second terminal:

```bash
source /opt/ros/jazzy/setup.bash && source ~/Robotics/agv_ws/install/setup.bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard \
  --ros-args -p stamped:=true -r cmd_vel:=/diff_drive_controller/cmd_vel
```

To see the scan, run `ros2 run rviz2 rviz2 --ros-args -p use_sim_time:=true`, set Fixed Frame to `odom`, and add RobotModel, TF and LaserScan (`/scan`, Best Effort).

To look at the model alone: `ros2 launch agv_description display.launch.py`.



## Limits

- Simulation only, on WSL 2. No real hardware.
- The LiDAR noise and all masses are my own estimates, not measured.
- The IMU has no noise or bias model.
- Wheel collisions are plain cylinders, not the grooved meshes.



## Credits

Model designed by me in Autodesk Fusion and exported with the ACDC4Robot add-in.
