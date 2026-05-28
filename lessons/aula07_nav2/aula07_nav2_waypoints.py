#!/usr/bin/env python3
from typing import List, Tuple

import rclpy
from geometry_msgs.msg import PoseStamped
from nav2_msgs.action import NavigateToPose
from rclpy.action import ActionClient
from rclpy.node import Node


class Aula07Nav2Waypoints(Node):
    def __init__(self) -> None:
        super().__init__("aula07_nav2_waypoints")
        # Usa a mesma action da Aula 06, mas envia uma sequencia de metas para simular uma missao.
        self.client = ActionClient(self, NavigateToPose, "navigate_to_pose")
        # Alterar esta lista muda o trajeto executado no modo didatico.
        self.waypoints: List[Tuple[float, float]] = [
            (0.5, 0.0),
            (1.0, 0.5),
            (1.0, 1.0),
            (0.0, 1.0),
            (0.0, 0.0),
        ]

    def build_pose(self, x: float, y: float) -> PoseStamped:
        # O frame map precisa coincidir com o servidor mock ou com o Nav2 real.
        pose = PoseStamped()
        pose.header.frame_id = "map"
        pose.header.stamp = self.get_clock().now().to_msg()
        pose.pose.position.x = x
        pose.pose.position.y = y
        pose.pose.orientation.w = 1.0
        return pose

    def send_goal(self, x: float, y: float):
        # Cada waypoint e enviado como uma meta independente para destacar o uso de action.
        goal = NavigateToPose.Goal()
        goal.pose = self.build_pose(x, y)
        self.get_logger().info(f"Enviando waypoint: ({x:.2f}, {y:.2f})")
        return self.client.send_goal_async(goal)


def main() -> None:
    rclpy.init()
    node = Aula07Nav2Waypoints()
    # Espera a action subir antes de iniciar a sequencia; isso evita erro imediato em sala.
    node.client.wait_for_server()

    for x, y in node.waypoints:
        # Se algum waypoint falhar, o fluxo para para mostrar o ponto exato de falha.
        future = node.send_goal(x, y)
        rclpy.spin_until_future_complete(node, future)
        goal_handle = future.result()
        if not goal_handle.accepted:
            # Uma meta rejeitada normalmente indica action indisponivel ou servidor inesperado.
            node.get_logger().error("Goal rejeitado")
            break

        # O resultado so chega depois da action terminar; isso separa envio de conclusao.
        result_future = goal_handle.get_result_async()
        rclpy.spin_until_future_complete(node, result_future)
        node.get_logger().info("Waypoint concluido")

    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
