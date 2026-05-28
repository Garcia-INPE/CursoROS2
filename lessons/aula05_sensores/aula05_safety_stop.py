#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32, String


class Aula05BatteryMonitor(Node):
    def __init__(self) -> None:
        super().__init__("aula05_battery_monitor")
        # Histerese simples: entra em baixo nivel no low e so sai no high.
        self.declare_parameter("low_threshold_pct", 30.0)
        self.declare_parameter("high_threshold_pct", 40.0)
        self.declare_parameter("battery_topic", "/battery_level")

        self.low_threshold = float(self.get_parameter("low_threshold_pct").value)
        self.high_threshold = float(self.get_parameter("high_threshold_pct").value)
        self.battery_topic = str(self.get_parameter("battery_topic").value)
        self.is_low = False

        # Este node apenas monitora bateria e publica alertas textuais.
        self.sub = self.create_subscription(Float32, self.battery_topic, self.on_battery, 10)
        self.alert_pub = self.create_publisher(String, "/battery_alert", 10)
        self.get_logger().info(
            f"Monitor de bateria ativo em {self.battery_topic} (low={self.low_threshold:.1f}%, high={self.high_threshold:.1f}%)"
        )

    def _publish_alert(self, text: str) -> None:
        msg = String()
        msg.data = text
        self.alert_pub.publish(msg)

    def on_battery(self, msg: Float32) -> None:
        # Mantem o valor dentro de 0-100 para evitar leituras inconsistentes.
        level = max(0.0, min(100.0, float(msg.data)))
        if (not self.is_low) and level <= self.low_threshold:
            self.is_low = True
            self._publish_alert("BATTERY_LOW")
            self.get_logger().warn(f"Bateria baixa detectada: {level:.1f}%")
            return

        if self.is_low and level >= self.high_threshold:
            self.is_low = False
            self._publish_alert("BATTERY_OK")
            self.get_logger().info(f"Bateria recuperada: {level:.1f}%")


def main() -> None:
    rclpy.init()
    node = Aula05BatteryMonitor()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
