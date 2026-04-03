from launch import LaunchDescription
from launch_ros.actions import Node

from launch_ros.parameter_descriptions import ParameterValue
from launch.substitutions import Command
import os
from ament_index_python.packages import get_package_share_path


def generate_launch_description():
    joint_state_publisher_gui_node = Node(
        package="joint_state_publisher_gui", executable="joint_state_publisher_gui"
    )

    rviz_config_path = os.path.join(
        get_package_share_path("description"), "rviz", "rrbot.rviz"
    )
    rviz_node = Node(
        package="rviz2", executable="rviz2", arguments=["-d", rviz_config_path]
    )

    urdf_path = os.path.join(
        get_package_share_path("description"), "urdf", "rrbot_description.urdf.xacro"
    )
    robot_description = ParameterValue(Command(["xacro ", urdf_path]), value_type=str)
    robot_state_publisher_node = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        parameters=[{"robot_description": robot_description}],
    )

    nodes = [
        joint_state_publisher_gui_node,
        robot_state_publisher_node,
        rviz_node,
    ]

    return LaunchDescription(nodes)
