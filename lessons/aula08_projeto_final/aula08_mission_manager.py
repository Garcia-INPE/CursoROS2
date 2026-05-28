#!/usr/bin/env python3
from enum import Enum
from pathlib import Path
from typing import Optional, Tuple

import rclpy
from action_msgs.msg import GoalStatus
from geometry_msgs.msg import PoseStamped
from nav2_msgs.action import NavigateToPose
from rclpy.action import ActionClient
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import Float32, String


class MissionPhase(Enum):
    IDLE = 0
    GO_OBJECT_A = 1
    GO_OBJECT_B = 2
    GO_DOCK_FOR_CHARGE = 3
    GO_DOCK_END = 4
    CHARGING = 5
    DONE = 6
    FAILED = 7


class Aula08MissionManager(Node):
    def __init__(self) -> None:
        super().__init__("aula08_mission_manager")
        # Cenario fixo da simulacao didatica: A, B e docking station em map.
        self.declare_parameter("object_a_x", 1.0)
        self.declare_parameter("object_a_y", 0.0)
        self.declare_parameter("object_b_x", 1.2)
        self.declare_parameter("object_b_y", 0.8)
        self.declare_parameter("dock_x", 0.0)
        self.declare_parameter("dock_y", 0.0)

        # Parametros de bateria para teste rapido em sala.
        self.declare_parameter("battery_start_pct", 100.0)
        self.declare_parameter("battery_low_pct", 30.0)
        self.declare_parameter("battery_resume_pct", 90.0)
        self.declare_parameter("battery_drain_per_tick", 2.0)
        self.declare_parameter("battery_charge_per_tick", 8.0)
        self.declare_parameter("photo_dir", "sim_photos")

        self.object_a = (
            float(self.get_parameter("object_a_x").value),
            float(self.get_parameter("object_a_y").value),
        )
        self.object_b = (
            float(self.get_parameter("object_b_x").value),
            float(self.get_parameter("object_b_y").value),
        )
        self.dock = (
            float(self.get_parameter("dock_x").value),
            float(self.get_parameter("dock_y").value),
        )

        self.battery_pct = float(self.get_parameter("battery_start_pct").value)
        self.battery_low_pct = float(self.get_parameter("battery_low_pct").value)
        self.battery_resume_pct = float(self.get_parameter("battery_resume_pct").value)
        self.battery_drain_per_tick = float(self.get_parameter("battery_drain_per_tick").value)
        self.battery_charge_per_tick = float(self.get_parameter("battery_charge_per_tick").value)
        self.photo_dir = Path(str(self.get_parameter("photo_dir").value))

        # Estado da missao e controle da action navigate_to_pose.
        self.phase = MissionPhase.IDLE
        self.client = ActionClient(self, NavigateToPose, "navigate_to_pose")
        self.goal_handle = None
        self.resume_phase_after_charge: Optional[MissionPhase] = None
        self.low_battery_latched = False
        self.photo_count = 0
        self.shutdown_requested = False

        # Topicos de observabilidade para a turma acompanhar o cenario.
        self.status_pub = self.create_publisher(String, "/mission_status", 10)
        self.event_pub = self.create_publisher(String, "/mission_event", 10)
        self.battery_pub = self.create_publisher(Float32, "/battery_level", 10)

        # Tick unico para bateria, estado de carga e bootstrap da missao.
        self.timer = self.create_timer(0.5, self.on_tick)
        self.get_logger().info("Mission manager iniciado: A -> foto -> B -> foto -> dock")

    def _publish_text(self, publisher, text: str) -> None:
        msg = String()
        msg.data = text
        publisher.publish(msg)

    def publish_status(self, text: str) -> None:
        self._publish_text(self.status_pub, text)

    def publish_event(self, text: str) -> None:
        self._publish_text(self.event_pub, text)

    def _publish_battery(self) -> None:
        msg = Float32()
        msg.data = float(max(0.0, min(100.0, self.battery_pct)))
        self.battery_pub.publish(msg)

    def _build_pose(self, xy: Tuple[float, float]) -> PoseStamped:
        pose = PoseStamped()
        pose.header.stamp = self.get_clock().now().to_msg()
        pose.header.frame_id = "map"
        pose.pose.position.x = xy[0]
        pose.pose.position.y = xy[1]
        pose.pose.orientation.w = 1.0
        return pose

    def _phase_target(self, phase: MissionPhase) -> Optional[Tuple[float, float]]:
        if phase == MissionPhase.GO_OBJECT_A:
            return self.object_a
        if phase == MissionPhase.GO_OBJECT_B:
            return self.object_b
        if phase in (MissionPhase.GO_DOCK_FOR_CHARGE, MissionPhase.GO_DOCK_END):
            return self.dock
        return None

    def _send_goal_for_phase(self, phase: MissionPhase) -> None:
        target = self._phase_target(phase)
        if target is None:
            return

        goal = NavigateToPose.Goal()
        goal.pose = self._build_pose(target)

        self.phase = phase
        self.publish_status(phase.name)
        self.publish_event(f"GOAL_SENT:{phase.name}:{target[0]:.2f},{target[1]:.2f}")
        self.get_logger().info(f"Enviando meta {phase.name}: x={target[0]:.2f}, y={target[1]:.2f}")

        send_future = self.client.send_goal_async(goal, feedback_callback=self._on_feedback)
        send_future.add_done_callback(lambda future: self._on_goal_response(future, phase))

    def _take_photo(self, label: str) -> None:
        # Foto simulada: grava um arquivo txt para marcar o evento didatico.
        self.photo_dir.mkdir(parents=True, exist_ok=True)
        self.photo_count += 1
        stamp = self.get_clock().now().to_msg()
        photo_file = self.photo_dir / f"foto_objeto_{label}_{self.photo_count:02d}.txt"
        photo_file.write_text(
            f"objeto={label}\nsec={stamp.sec}\nnanosec={stamp.nanosec}\nbattery={self.battery_pct:.1f}\n",
            encoding="utf-8",
        )
        self.publish_event(f"PHOTO_CAPTURED:{label}:{photo_file}")
        self.get_logger().info(f"Foto simulada do objeto {label} salva em {photo_file}")

    def _request_shutdown(self) -> None:
        if self.shutdown_requested:
            return
        self.shutdown_requested = True
        self.get_logger().info("Encerrando mission manager")
        rclpy.shutdown()

    def _on_feedback(self, feedback_msg) -> None:
        remaining = feedback_msg.feedback.distance_remaining
        self.get_logger().debug(f"Progresso da meta: restante={remaining:.2f}")

    def _on_goal_response(self, future, phase: MissionPhase) -> None:
        goal_handle = future.result()
        if goal_handle is None or not goal_handle.accepted:
            self.phase = MissionPhase.FAILED
            self.publish_status("FAILED")
            self.publish_event(f"GOAL_REJECTED:{phase.name}")
            self.get_logger().error(f"Meta rejeitada para fase {phase.name}")
            return

        self.goal_handle = goal_handle
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(lambda result: self._on_goal_result(result, phase))

    def _on_goal_result(self, future, phase: MissionPhase) -> None:
        self.goal_handle = None
        result = future.result()
        status = result.status

        if status != GoalStatus.STATUS_SUCCEEDED:
            self.phase = MissionPhase.FAILED
            self.publish_status("FAILED")
            self.publish_event(f"GOAL_FAILED:{phase.name}:status={status}")
            self.get_logger().error(f"Meta falhou na fase {phase.name} (status={status})")
            self._request_shutdown()
            return

        self.publish_event(f"GOAL_DONE:{phase.name}")
        if phase == MissionPhase.GO_OBJECT_A:
            self._take_photo("A")
            if self.low_battery_latched or self.battery_pct <= self.battery_low_pct:
                self.low_battery_latched = False
                self.resume_phase_after_charge = MissionPhase.GO_OBJECT_B
                self._send_goal_for_phase(MissionPhase.GO_DOCK_FOR_CHARGE)
                return
            self._send_goal_for_phase(MissionPhase.GO_OBJECT_B)
            return

        if phase == MissionPhase.GO_OBJECT_B:
            self._take_photo("B")
            if self.low_battery_latched or self.battery_pct <= self.battery_low_pct:
                self.low_battery_latched = False
                self.resume_phase_after_charge = MissionPhase.GO_DOCK_END
                self._send_goal_for_phase(MissionPhase.GO_DOCK_FOR_CHARGE)
                return
            self._send_goal_for_phase(MissionPhase.GO_DOCK_END)
            return

        if phase == MissionPhase.GO_DOCK_FOR_CHARGE:
            self.phase = MissionPhase.CHARGING
            self.publish_status("CHARGING")
            self.publish_event("DOCKED_FOR_CHARGE")
            return

        if phase == MissionPhase.GO_DOCK_END:
            self.phase = MissionPhase.DONE
            self.publish_status("DONE")
            self.publish_event("MISSION_DONE")
            self.get_logger().info("Missao concluida com retorno ao dock")
            self._request_shutdown()

    def on_tick(self) -> None:
        # Publica bateria continuamente para a aula 05 monitorar o topico.
        self._publish_battery()

        if self.phase == MissionPhase.IDLE:
            if not self.client.wait_for_server(timeout_sec=0.2):
                self.get_logger().info("Aguardando action navigate_to_pose...")
                return
            self.publish_event("MISSION_START")
            self._send_goal_for_phase(MissionPhase.GO_OBJECT_A)
            return

        if self.phase in (
            MissionPhase.GO_OBJECT_A,
            MissionPhase.GO_OBJECT_B,
            MissionPhase.GO_DOCK_FOR_CHARGE,
            MissionPhase.GO_DOCK_END,
        ):
            # Drena bateria somente enquanto o robo esta em deslocamento.
            self.battery_pct = max(0.0, self.battery_pct - self.battery_drain_per_tick)
            if (
                self.phase in (MissionPhase.GO_OBJECT_A, MissionPhase.GO_OBJECT_B)
                and self.battery_pct <= self.battery_low_pct
                and not self.low_battery_latched
            ):
                self.low_battery_latched = True
                self.publish_event("BATTERY_LOW_DETECTED")
                self.get_logger().warn("Bateria baixa detectada durante percurso")
            return

        if self.phase == MissionPhase.CHARGING:
            # Carregamento sobe rapidamente para acelerar a demonstracao em sala.
            self.battery_pct = min(100.0, self.battery_pct + self.battery_charge_per_tick)
            if self.battery_pct >= self.battery_resume_pct:
                self.publish_event("BATTERY_RECOVERED")
                resume_phase = self.resume_phase_after_charge
                self.resume_phase_after_charge = None
                if resume_phase is None:
                    self._send_goal_for_phase(MissionPhase.GO_DOCK_END)
                else:
                    self._send_goal_for_phase(resume_phase)


def main() -> None:
    rclpy.init()
    node = Aula08MissionManager()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
