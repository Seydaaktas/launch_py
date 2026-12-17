"""Iki Turtlesim simulatorunu ve daire_param dugumlerini kt1/kt2 namespace'leriyle baslatir."""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    pkg_share = get_package_share_directory('launch_py')
    default_params_file = os.path.join(pkg_share, 'config', 'kaplumbaga_params.yaml')

    # Komut satirindan verilebilen hiz ve YAML dosya argumanlari
    hiz1_arg = DeclareLaunchArgument(
        'hiz1',
        default_value='2.0',
        description='kt1 namespace kaplumbagasi icin dogrusal hiz (m/s)',
    )
    hiz2_arg = DeclareLaunchArgument(
        'hiz2',
        default_value='1.2',
        description='kt2 namespace kaplumbagasi icin dogrusal hiz (m/s)',
    )
    params_file_arg = DeclareLaunchArgument(
        'params_file',
        default_value=default_params_file,
        description='Dugum parametrelerinin okunacagi YAML dosyasi',
    )

    hiz1 = LaunchConfiguration('hiz1')
    hiz2 = LaunchConfiguration('hiz2')
    params_file = LaunchConfiguration('params_file')

    # 1. Simulator: kt1 namespace
    turtlesim_kt1 = Node(
        package='turtlesim',
        executable='turtlesim_node',
        namespace='kt1',
        name='turtlesim',
        parameters=[params_file],
        output='screen',
    )

    # 2. Simulator: kt2 namespace
    turtlesim_kt2 = Node(
        package='turtlesim',
        executable='turtlesim_node',
        namespace='kt2',
        name='turtlesim',
        parameters=[params_file],
        output='screen',
    )

    # 1. Hareket dugumu: kt1 namespace (YAML + hiz1 argumani)
    daire_kt1 = Node(
        package='launch_py',
        executable='daire_param',
        namespace='kt1',
        name='daire_param',
        parameters=[
            params_file,
            {'hiz': ParameterValue(hiz1, value_type=float)},
        ],
        output='screen',
    )

    # 2. Hareket dugumu: kt2 namespace (YAML + hiz2 argumani)
    daire_kt2 = Node(
        package='launch_py',
        executable='daire_param',
        namespace='kt2',
        name='daire_param',
        parameters=[
            params_file,
            {'hiz': ParameterValue(hiz2, value_type=float)},
        ],
        output='screen',
    )

    return LaunchDescription([
        hiz1_arg,
        hiz2_arg,
        params_file_arg,
        turtlesim_kt1,
        turtlesim_kt2,
        daire_kt1,
        daire_kt2,
    ])
