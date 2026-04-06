from launch import LaunchDescription
from launch_ros.actions import Node

from launch_ros.parameter_descriptions import ParameterValue
from launch.substitutions import Command
import os
from ament_index_python.packages import get_package_share_path


def generate_launch_description():
  nodes = get_basic_nodes(
    "description", "rviz/rrbot.rviz", "urdf/rrbot.xacro"
  )
  return LaunchDescription(nodes)


def get_basic_nodes(package_name, rviz_rel_path, urdf_rel_path):
  joint_state_publisher_gui_node = Node(
    package="joint_state_publisher_gui", executable="joint_state_publisher_gui"
  )

  rviz_node = get_rviz_node(package_name, rviz_rel_path)

  robot_state_publisher_node = Node(
    package="robot_state_publisher",
    executable="robot_state_publisher",
    parameters=[
      {"robot_description": get_robot_description(package_name, urdf_rel_path)}
    ],
  )

  return [
    joint_state_publisher_gui_node,
    robot_state_publisher_node,
    rviz_node,
  ]


def get_robot_description(package_name, urdf_rel_path):
  urdf_path = os.path.join(get_package_share_path(package_name), urdf_rel_path)
  return ParameterValue(Command(["xacro ", urdf_path]), value_type=str)


def get_rviz_node(package_name, rviz_rel_path):
  rviz_config_path = os.path.join(get_package_share_path(package_name), rviz_rel_path)
  return Node(package="rviz2", executable="rviz2", arguments=["-d", rviz_config_path])
