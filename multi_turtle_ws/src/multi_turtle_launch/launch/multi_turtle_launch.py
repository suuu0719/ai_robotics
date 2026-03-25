from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess, LogInfo, TimerAction
from launch.substitutions import FindExecutable, LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    bg_r = LaunchConfiguration('bg_r')

    turtle_a_node = Node(
        package='turtlesim',
        executable='turtlesim_node',
        namespace='turtle_a',
        name='sim',
        output='screen',
    )

    turtle_b_node = Node(
        package='turtlesim',
        executable='turtlesim_node',
        namespace='turtle_b',
        name='sim',
        output='screen',
    )

    set_turtle_a_bg = TimerAction(
        period=3.0,
        actions=[
            ExecuteProcess(
                cmd=[
                    FindExecutable(name='ros2'),
                    'param',
                    'set',
                    '/turtle_a/sim',
                    'background_r',
                    bg_r,
                ],
                output='screen',
            ),
        ],
    )

    return LaunchDescription([
        DeclareLaunchArgument(
            'bg_r',
            default_value='69',
            description='Red background value for turtle_a',
        ),
        turtle_a_node,
        turtle_b_node,
        LogInfo(msg='거북이 노드 실행 완료!'),
        set_turtle_a_bg,
    ])
