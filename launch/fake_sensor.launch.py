from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='fake_sensor',
            executable='temp_publisher',
            parameters=[{'base_temp': 42.0, 'publish_period': 0.5}],
        ),
        Node(
            package='fake_sensor',
            executable='temp_subscriber',
        ),
    ])