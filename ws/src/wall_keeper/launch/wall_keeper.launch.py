import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    default_params = os.path.join(
        get_package_share_directory('wall_keeper'), 'config', 'params.yaml')

    params_file = LaunchConfiguration('params_file')

    return LaunchDescription([
        DeclareLaunchArgument(
            'params_file', default_value=default_params,
            description='simulator / controller のパラメータ YAML'),
        Node(package='wall_keeper', executable='simulator', name='simulator',
             parameters=[params_file], output='screen'),
        Node(package='wall_keeper', executable='controller', name='controller',
             parameters=[params_file], output='screen'),
    ])
