from launch import LaunchDescription
from launch.actions import EmitEvent, LogInfo, RegisterEventHandler
from launch.event_handlers import OnProcessExit, OnProcessStart
from launch.events import Shutdown
from launch_ros.actions import Node


def generate_launch_description():
    turtlesim_node = Node(
        package='turtlesim',
        executable='turtlesim_node',
        name='sim',
        output='screen',
    )

    speed_controller_node = Node(
        package='multi_turtle_launch',
        executable='speed_controller',
        name='speed_ctrl',
        output='screen',
    )

    speed_start_handler = RegisterEventHandler(
        OnProcessStart(
            target_action=speed_controller_node,
            on_start=[LogInfo(msg='속도 제어 노드 시작!')]        
        )
    )

    turtlesim_exit_handler = RegisterEventHandler(
        OnProcessExit(
            target_action=turtlesim_node,
            on_exit=[
                LogInfo(msg='터틀심 종료 -> 시스템 종료'),
                EmitEvent(event=Shutdown())
            ]
        )
    )

    return LaunchDescription([
        turtlesim_node,
        speed_controller_node,
        speed_start_handler,
        turtlesim_exit_handler
    ])
