import time

import rclpy
from geometry_msgs.msg import PoseStamped
from nav2_msgs.action import NavigateToPose
from nav_msgs.msg import Path
from rclpy.action import ActionServer
from rclpy.node import Node
from visualization_msgs.msg import Marker


class Aula06Nav2MockServer(Node):
    def __init__(self) -> None:
        super().__init__("aula06_nav2_mock_server")
        # step_delay_s controla quanto tempo o robô leva entre cada passo.
        # steps controla quantos passos compoem cada meta; mais passos deixam a movimentacao mais suave.
        self.declare_parameter("step_delay_s", 0.2)
        self.declare_parameter("steps", 10)
        # Publica a pose atual para visualizacao simples no RViz.
        self._pose_pub = self.create_publisher(PoseStamped, "/ultra_leve/current_pose", 10)
        # Publica o historico do caminho percorrido.
        self._path_pub = self.create_publisher(Path, "/ultra_leve/path", 10)
        # Publica a seta brilhante que representa o robo.
        self._marker_pub = self.create_publisher(Marker, "/ultra_leve/robot_marker", 10)
        self._current_x = 0.0
        self._current_y = 0.0
        # Action que os clientes da Aula 06 e 07 usam sem mudanca de codigo.
        self._server = ActionServer(
            self,
            NavigateToPose,
            "navigate_to_pose",
            execute_callback=self.execute_callback,
        )
        self.get_logger().info("Mock NavigateToPose server ativo em /navigate_to_pose")

    def _build_pose(self, x: float, y: float, orientation) -> PoseStamped:
        # Mantem o frame em "map" para o RViz e os clientes falarem a mesma lingua.
        pose = PoseStamped()
        pose.header.stamp = self.get_clock().now().to_msg()
        pose.header.frame_id = "map"
        pose.pose.position.x = x
        pose.pose.position.y = y
        pose.pose.orientation = orientation
        return pose

    def _publish_robot_marker(self, current_pose: PoseStamped) -> None:
        # O marcador do tipo ARROW substitui o ponto + seta antiga por um unico simbolo.
        marker = Marker()
        marker.header = current_pose.header
        marker.ns = "ultra_leve"
        marker.id = 1
        marker.type = Marker.ARROW
        marker.action = Marker.ADD
        marker.pose = current_pose.pose
        marker.pose.position.z = 0.0
        marker.scale.x = 0.75
        marker.scale.y = 0.18
        marker.scale.z = 0.18
        marker.color.r = 1.0
        marker.color.g = 0.82
        marker.color.b = 0.15
        marker.color.a = 1.0
        self._marker_pub.publish(marker)

    def execute_callback(self, goal_handle):
        # Os parametros abaixo podem ser alterados no launch para acelerar ou suavizar a animacao.
        step_delay_s = float(self.get_parameter("step_delay_s").value)
        steps = int(self.get_parameter("steps").value)

        steps = max(steps, 1)
        # A pose final enviada pelo cliente define o destino do movimento.
        goal_pose = goal_handle.request.pose.pose
        start_x = self._current_x
        start_y = self._current_y

        path_msg = Path()
        path_msg.header.frame_id = "map"

        feedback = NavigateToPose.Feedback()
        for i in range(steps):
            if goal_handle.is_cancel_requested:
                # Se o cliente cancelar, encerramos sem sucesso para simular Nav2.
                goal_handle.canceled()
                result = NavigateToPose.Result()
                return result

            # Interpolacao linear simples: altera o trajeto visual sem custo pesado.
            ratio = float(i + 1) / float(steps)
            curr_x = start_x + (goal_pose.position.x - start_x) * ratio
            curr_y = start_y + (goal_pose.position.y - start_y) * ratio

            current_pose = self._build_pose(curr_x, curr_y, goal_pose.orientation)
            self._pose_pub.publish(current_pose)
            self._publish_robot_marker(current_pose)

            path_msg.header.stamp = current_pose.header.stamp
            path_msg.poses.append(current_pose)
            self._path_pub.publish(path_msg)

            # Feedback reproduz a forma que o cliente Nav2 espera receber progresso.
            feedback.current_pose = current_pose
            feedback.distance_remaining = float(max(steps - i - 1, 0))
            feedback.estimated_time_remaining.sec = int(max(steps - i - 1, 0) * step_delay_s)
            goal_handle.publish_feedback(feedback)
            # A pausa controla o ritmo da animacao; diminuir o valor acelera tudo.
            time.sleep(max(step_delay_s, 0.01))

        self._current_x = float(goal_pose.position.x)
        self._current_y = float(goal_pose.position.y)

        # Ao final, marcamos a meta como concluida para os clientes seguirem normalmente.
        goal_handle.succeed()
        result = NavigateToPose.Result()
        return result


def main() -> None:
    rclpy.init()
    node = Aula06Nav2MockServer()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()
