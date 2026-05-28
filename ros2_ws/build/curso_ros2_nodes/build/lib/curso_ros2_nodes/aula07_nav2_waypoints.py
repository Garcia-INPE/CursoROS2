from typing import List, Tuple

import rclpy
from geometry_msgs.msg import PoseStamped
from nav2_msgs.action import NavigateToPose
from rclpy.action import ActionClient
from rclpy.node import Node


class Aula07Nav2Waypoints(Node):
    def __init__(self) -> None:
        super().__init__("aula07_nav2_waypoints")
        # Reusa a mesma action da aula 06 para enviar uma sequencia de metas.
        self.client = ActionClient(self, NavigateToPose, "navigate_to_pose")
        # Lista editavel de waypoints da missao.
        self.waypoints: List[Tuple[float, float]] = [
            (0.5, 0.0),
            (1.0, 0.5),
            (1.0, 1.0),
            (0.0, 1.0),
            (0.0, 0.0),
        ]

    def build_pose(self, x: float, y: float) -> PoseStamped:
        # Mantem frame map para compatibilidade com Nav2 real e mock.
        pose = PoseStamped()
        pose.header.frame_id = "map"
        pose.header.stamp = self.get_clock().now().to_msg()
        pose.pose.position.x = x
        pose.pose.position.y = y
        pose.pose.orientation.w = 1.0
        return pose

    def send_goal(self, x: float, y: float):
        # Cada waypoint vira uma goal independente.
        goal = NavigateToPose.Goal()
        goal.pose = self.build_pose(x, y)
        self.get_logger().info(f"Enviando waypoint: ({x:.2f}, {y:.2f})")
        return self.client.send_goal_async(goal)


def main() -> None:
    rclpy.init()
    node = Aula07Nav2Waypoints()
    # Aguarda servidor antes de iniciar a sequencia.
    node.client.wait_for_server()

    for x, y in node.waypoints:
        future = node.send_goal(x, y)
        rclpy.spin_until_future_complete(node, future)
        goal_handle = future.result()
        if not goal_handle.accepted:
            # Interrompe a missao quando uma goal e rejeitada.
            node.get_logger().error("Goal rejeitado")
            break

        # So envia o proximo waypoint depois do resultado do atual.
        result_future = goal_handle.get_result_async()
        rclpy.spin_until_future_complete(node, result_future)
        node.get_logger().info("Waypoint concluido")

    node.destroy_node()
    rclpy.shutdown()
