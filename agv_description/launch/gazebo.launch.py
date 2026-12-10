import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, SetEnvironmentVariable
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
import xacro

def generate_launch_description():
    pkg = get_package_share_directory('agv_description')
    urdf = xacro.process_file(os.path.join(pkg, 'urdf', 'agv.urdf.xacro')).toxml()
    gz_sim = os.path.join(get_package_share_directory('ros_gz_sim'), 'launch', 'gz_sim.launch.py')
    return LaunchDescription([
        SetEnvironmentVariable('GZ_SIM_RESOURCE_PATH', os.path.dirname(pkg)),
        IncludeLaunchDescription(PythonLaunchDescriptionSource(gz_sim),
                                 launch_arguments={'gz_args': '-r ' + os.path.join(pkg, 'worlds', 'agv_world.sdf')}.items()),
        Node(package='robot_state_publisher', executable='robot_state_publisher',
             parameters=[{'robot_description': urdf, 'use_sim_time': True}]),
        Node(package='ros_gz_sim', executable='create',
             arguments=['-topic', 'robot_description', '-name', 'agv', '-z', '0.1']),
          Node(package='ros_gz_bridge', executable='parameter_bridge',
             arguments=['/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock']),
        Node(package='controller_manager', executable='spawner',
             arguments=['joint_state_broadcaster', '--controller-manager-timeout', '60']),
        Node(package='controller_manager', executable='spawner',
             arguments=['diff_drive_controller', '--controller-manager-timeout', '60']),
           Node(package='ros_gz_bridge', executable='parameter_bridge',
             arguments=['/scan@sensor_msgs/msg/LaserScan[gz.msgs.LaserScan',
                        '/imu@sensor_msgs/msg/Imu[gz.msgs.IMU']),
    ])
