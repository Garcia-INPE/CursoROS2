import math

import rclpy
from geometry_msgs.msg import TransformStamped
from rclpy.node import Node
from tf2_ros import TransformBroadcaster


class Aula04TFBroadcaster(Node):
    def __init__(self) -> None:
        super().__init__("aula04_tf_broadcaster")
        # Broadcast de transformacoes para o grafo TF da aula.
        self.br = TransformBroadcaster(self)
        self.t = 0.0
        # Periodo menor deixa a animacao mais rapida.
        self.timer = self.create_timer(0.05, self.publish_tf)
        self.get_logger().info("Publicando TF map -> base_link")

    def publish_tf(self) -> None:
        # Publica a transformacao map -> base_link em trajetoria circular.
        msg = TransformStamped()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = "map"
        msg.child_frame_id = "base_link"

        msg.transform.translation.x = 1.5 * math.cos(self.t)
        msg.transform.translation.y = 1.5 * math.sin(self.t)
        msg.transform.translation.z = 0.0

        # Rotacao simplificada no eixo Z.
        msg.transform.rotation.x = 0.0
        msg.transform.rotation.y = 0.0
        msg.transform.rotation.z = math.sin(self.t / 2.0)
        msg.transform.rotation.w = math.cos(self.t / 2.0)

        self.br.sendTransform(msg)
        # Incremento de fase controla a velocidade angular da animacao.
        self.t += 0.03


def main() -> None:
    rclpy.init()
    node = Aula04TFBroadcaster()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()
