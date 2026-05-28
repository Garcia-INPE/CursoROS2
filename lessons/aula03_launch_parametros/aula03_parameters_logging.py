#!/usr/bin/env python3
import rclpy
from rclpy.node import Node


class Aula03ParamNode(Node):
    def __init__(self) -> None:
        super().__init__("aula03_param_node")
        # robot_name e apenas informativo; loop_rate_hz altera a velocidade do timer.
        self.declare_parameter("robot_name", "robo_turma")
        self.declare_parameter("loop_rate_hz", 1.0)
        # mode controla o log gerado no timer: sim ou execucao.
        self.declare_parameter("mode", "sim")

        robot_name = str(self.get_parameter("robot_name").value)
        loop_rate_hz = float(self.get_parameter("loop_rate_hz").value)
        self.mode = str(self.get_parameter("mode").value)

        # Diminuir loop_rate_hz reduz a frequencia dos logs; aumentar acelera as mensagens.
        self.timer = self.create_timer(1.0 / max(loop_rate_hz, 0.1), self.on_tick)
        self.get_logger().info(
            f"Node iniciado | robot_name={robot_name} | loop_rate_hz={loop_rate_hz} | mode={self.mode}"
        )

    def on_tick(self) -> None:
        # A troca do parametro mode altera apenas o tipo de log emitido no timer.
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


if __name__ == "__main__":
    main()
