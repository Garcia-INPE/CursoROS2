import rclpy
from rclpy.node import Node


class Aula03ParamNode(Node):
    def __init__(self) -> None:
        super().__init__("aula03_param_node")
        # Parametros didaticos para demonstrar configuracao por launch/CLI.
        self.declare_parameter("robot_name", "robo_turma")
        self.declare_parameter("loop_rate_hz", 1.0)
        self.declare_parameter("mode", "sim")

        robot_name = str(self.get_parameter("robot_name").value)
        loop_rate_hz = float(self.get_parameter("loop_rate_hz").value)
        self.mode = str(self.get_parameter("mode").value)

        # loop_rate_hz altera a frequencia com que o node publica logs.
        self.timer = self.create_timer(1.0 / max(loop_rate_hz, 0.1), self.on_tick)
        self.get_logger().info(
            f"Node iniciado | robot_name={robot_name} | loop_rate_hz={loop_rate_hz} | mode={self.mode}"
        )

    def on_tick(self) -> None:
        # mode decide se o log da rodada simula ambiente de teste ou execucao.
        if self.mode == "sim":
            self.get_logger().info("Modo simulacao: publicando estado didatico")
        else:
            self.get_logger().warn("Modo execucao: revise os parametros de seguranca")


def main() -> None:
    rclpy.init()
    node = Aula03ParamNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()
