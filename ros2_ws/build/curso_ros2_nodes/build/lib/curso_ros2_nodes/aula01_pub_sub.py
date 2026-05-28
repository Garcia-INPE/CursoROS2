import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class Aula01Publisher(Node):
    def __init__(self) -> None:
        super().__init__("aula01_publisher")
        # rate_hz define quantas mensagens por segundo o publisher envia.
        self.declare_parameter("rate_hz", 2.0)
        # Topico usado na aula para demonstrar pub/sub.
        self.publisher_ = self.create_publisher(String, "aula01/chatter", 10)
        self.counter = 0
        rate_hz = float(self.get_parameter("rate_hz").value)
        # O timer usa o periodo inverso da frequencia.
        period = 1.0 / max(rate_hz, 0.1)
        self.timer = self.create_timer(period, self.publish_msg)
        self.get_logger().info(f"Publisher ativo em {rate_hz:.2f} Hz")

    def publish_msg(self) -> None:
        # Mensagem numerada para facilitar observacao da taxa de publicacao.
        msg = String()
        msg.data = f"Aula01 mensagem #{self.counter}"
        self.publisher_.publish(msg)
        self.counter += 1


class Aula01Subscriber(Node):
    def __init__(self) -> None:
        super().__init__("aula01_subscriber")
        # Assina o mesmo topico da aula para mostrar o fluxo completo.
        self.subscription = self.create_subscription(
            String, "aula01/chatter", self.listener_callback, 10
        )
        self.get_logger().info("Subscriber aguardando mensagens...")

    def listener_callback(self, msg: String) -> None:
        self.get_logger().info(f"Recebido: {msg.data}")


def _spin_node(node: Node) -> None:
    # Helper comum para executar e encerrar nodes com seguranca.
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


def main_publisher() -> None:
    # Entry point usado por ros2 run para o publisher da aula.
    rclpy.init()
    _spin_node(Aula01Publisher())


def main_subscriber() -> None:
    # Entry point usado por ros2 run para o subscriber da aula.
    rclpy.init()
    _spin_node(Aula01Subscriber())
