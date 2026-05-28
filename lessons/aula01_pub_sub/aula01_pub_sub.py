#!/usr/bin/env python3
import argparse

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class Aula01Publisher(Node):
    def __init__(self) -> None:
        super().__init__("aula01_publisher")
        # rate_hz controla a frequencia de publicacao: valores maiores geram mais mensagens por segundo.
        self.declare_parameter("rate_hz", 2.0)
        # O topico pode ser alterado se voce quiser reaproveitar este node em outro fluxo.
        self.publisher_ = self.create_publisher(String, "aula01/chatter", 10)
        self.counter = 0
        rate_hz = float(self.get_parameter("rate_hz").value)
        # O periodo do timer e o inverso da frequencia; reduzir rate_hz aumenta o intervalo entre mensagens.
        period = 1.0 / max(rate_hz, 0.1)
        self.timer = self.create_timer(period, self.publish_msg)
        self.get_logger().info(f"Publisher ativo em {rate_hz:.2f} Hz")

    def publish_msg(self) -> None:
        # Cada disparo do timer representa uma nova iteraçao da aula e mostra o contador crescendo.
        msg = String()
        msg.data = f"Aula01 mensagem #{self.counter}"
        self.publisher_.publish(msg)
        self.counter += 1


class Aula01Subscriber(Node):
    def __init__(self) -> None:
        super().__init__("aula01_subscriber")
        # O mesmo topico do publisher acima; mudar aqui desconecta este subscriber da conversa.
        self.subscription = self.create_subscription(
            String, "aula01/chatter", self.listener_callback, 10
        )
        self.get_logger().info("Subscriber aguardando mensagens...")

    def listener_callback(self, msg: String) -> None:
        # Se voce mudar o nome do topico no publisher, este callback deixa de receber mensagens.
        self.get_logger().info(f"Recebido: {msg.data}")


def main() -> None:
    # O argumento --role decide se a aula sobe o lado publicador ou o lado assinante.
    parser = argparse.ArgumentParser()
    parser.add_argument("--role", choices=["pub", "sub"], required=True)
    args = parser.parse_args()

    rclpy.init()
    node = Aula01Publisher() if args.role == "pub" else Aula01Subscriber()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
