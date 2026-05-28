#!/usr/bin/env python3
import rclpy
from geometry_msgs.msg import PoseStamped
from nav2_msgs.action import NavigateToPose
from rclpy.action import ActionClient
from rclpy.node import Node


class Aula06Nav2PrimeiraMeta(Node):
    def __init__(self) -> None:
        super().__init__("aula06_nav2_primeira_meta")
        # Este cliente conversa com o servidor /navigate_to_pose, real ou mock.
        self.client = ActionClient(self, NavigateToPose, "navigate_to_pose")
        # Os tres parametros abaixo permitem testar diferentes metas sem mudar o codigo.
        self.declare_parameter("goal_x", 1.0)
        self.declare_parameter("goal_y", 0.0)
        self.declare_parameter("goal_yaw_w", 1.0)

    def _build_goal(self) -> NavigateToPose.Goal:
        # Alterar goal_x e goal_y muda a posicao da meta; goal_yaw_w ajusta a orientacao simplificada.
        goal_x = float(self.get_parameter("goal_x").value)
        goal_y = float(self.get_parameter("goal_y").value)
        goal_yaw_w = float(self.get_parameter("goal_yaw_w").value)

        pose = PoseStamped()
        pose.header.frame_id = "map"
        pose.header.stamp = self.get_clock().now().to_msg()
        pose.pose.position.x = goal_x
        pose.pose.position.y = goal_y
        pose.pose.orientation.w = goal_yaw_w

        goal = NavigateToPose.Goal()
        goal.pose = pose
        return goal

    def run_once(self) -> int:
        # A espera de 15 s evita travar indefinidamente quando o servidor nao estiver no ar.
        self.get_logger().info("Aguardando action server navigate_to_pose...")
        if not self.client.wait_for_server(timeout_sec=15.0):
            self.get_logger().error("Action server navigate_to_pose indisponivel")
            return 1

        goal = self._build_goal()
        self.get_logger().info(
            f"Enviando meta: x={goal.pose.pose.position.x:.2f}, y={goal.pose.pose.position.y:.2f}"
        )

        send_future = self.client.send_goal_async(goal)
        rclpy.spin_until_future_complete(self, send_future)
        goal_handle = send_future.result()

        if goal_handle is None or not goal_handle.accepted:
            # Se a meta for rejeitada, o fluxo de aula precisa parar aqui para o instrutor depurar.
            self.get_logger().error("Meta rejeitada")
            return 2

        result_future = goal_handle.get_result_async()
        rclpy.spin_until_future_complete(self, result_future)
        self.get_logger().info("Meta concluida")
        return 0


def main() -> None:
    rclpy.init()
    node = Aula06Nav2PrimeiraMeta()
    code = 0
    try:
        code = node.run_once()
    finally:
        node.destroy_node()
        rclpy.shutdown()
    raise SystemExit(code)


if __name__ == "__main__":
    main()
