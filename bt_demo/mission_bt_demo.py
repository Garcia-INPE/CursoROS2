#!/usr/bin/env python3
"""Minimal behavior tree demo for the A/B/dock mission.

This script is intentionally self-contained and does not modify the current
course materials. It shows how the mission orchestration can be expressed as a
Behavior Tree instead of a large if/else block.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import List, Optional


class Status(Enum):
    SUCCESS = "SUCCESS"
    FAILURE = "FAILURE"
    RUNNING = "RUNNING"


class Node:
    def tick(self, blackboard: "Blackboard") -> Status:
        raise NotImplementedError


@dataclass
class Blackboard:
    battery_pct: float = 35.0
    low_threshold_pct: float = 30.0
    resume_threshold_pct: float = 90.0
    current_location: str = "dock"
    target_location: Optional[str] = None
    photos_taken: List[str] = field(default_factory=list)
    mission_step: str = "start"
    docked: bool = True
    charging: bool = False


class Condition(Node):
    def __init__(self, name: str, predicate):
        self.name = name
        self.predicate = predicate

    def tick(self, blackboard: Blackboard) -> Status:
        result = self.predicate(blackboard)
        print(f"[COND] {self.name}: {result}")
        return Status.SUCCESS if result else Status.FAILURE


class Action(Node):
    def __init__(self, name: str, effect):
        self.name = name
        self.effect = effect

    def tick(self, blackboard: Blackboard) -> Status:
        print(f"[ACT ] {self.name}")
        return self.effect(blackboard)


class Sequence(Node):
    def __init__(self, name: str, children: List[Node]):
        self.name = name
        self.children = children

    def tick(self, blackboard: Blackboard) -> Status:
        print(f"[SEQ ] {self.name}")
        for child in self.children:
            status = child.tick(blackboard)
            if status != Status.SUCCESS:
                return status
        return Status.SUCCESS


class Selector(Node):
    def __init__(self, name: str, children: List[Node]):
        self.name = name
        self.children = children

    def tick(self, blackboard: Blackboard) -> Status:
        print(f"[SEL ] {self.name}")
        for child in self.children:
            status = child.tick(blackboard)
            if status != Status.FAILURE:
                return status
        return Status.FAILURE


def is_battery_low(bb: Blackboard) -> bool:
    return bb.battery_pct <= bb.low_threshold_pct


def is_battery_ok(bb: Blackboard) -> bool:
    return bb.battery_pct >= bb.resume_threshold_pct


def charge(bb: Blackboard) -> Status:
    bb.charging = True
    bb.docked = True
    bb.current_location = "dock"
    bb.battery_pct = min(100.0, bb.battery_pct + 40.0)
    print(f"      battery -> {bb.battery_pct:.1f}%")
    if is_battery_ok(bb):
        bb.charging = False
        print("      battery recovered")
        return Status.SUCCESS
    return Status.RUNNING


def navigate_to(location: str):
    def _navigate(bb: Blackboard) -> Status:
        bb.target_location = location
        print(f"      navigating to {location}")
        bb.current_location = location
        bb.docked = location == "dock"
        bb.battery_pct = max(0.0, bb.battery_pct - 12.0)
        print(f"      battery -> {bb.battery_pct:.1f}%")
        return Status.SUCCESS

    return _navigate


def capture_photo(label: str):
    def _capture(bb: Blackboard) -> Status:
        bb.photos_taken.append(label)
        print(f"      photo captured: {label}")
        return Status.SUCCESS

    return _capture


def build_mission_tree() -> Node:
    return Sequence(
        "mission",
        [
            Selector(
                "battery_gate_before_a",
                [
                    Condition("battery_ok", is_battery_ok),
                    Sequence(
                        "go_charge_before_a",
                        [Action("go_dock", navigate_to("dock")), Action("charge", charge)],
                    ),
                ],
            ),
            Action("go_a", navigate_to("A")),
            Action("photo_a", capture_photo("A")),
            Selector(
                "battery_gate_before_b",
                [
                    Condition("battery_ok", is_battery_ok),
                    Sequence(
                        "go_charge_before_b",
                        [Action("go_dock", navigate_to("dock")), Action("charge", charge)],
                    ),
                ],
            ),
            Action("go_b", navigate_to("B")),
            Action("photo_b", capture_photo("B")),
            Selector(
                "battery_gate_before_final_dock",
                [
                    Condition("battery_ok", is_battery_ok),
                    Sequence(
                        "go_charge_before_final_dock",
                        [Action("go_dock", navigate_to("dock")), Action("charge", charge)],
                    ),
                ],
            ),
            Action("return_dock", navigate_to("dock")),
        ],
    )


def main() -> int:
    bb = Blackboard()
    tree = build_mission_tree()

    print("=== BT Mission Demo ===")
    print(f"start battery: {bb.battery_pct:.1f}%")

    status = Status.RUNNING
    for step in range(1, 16):
        print(f"--- tick {step}")
        status = tree.tick(bb)
        if status == Status.SUCCESS:
            break

    print("---")
    print(f"tree status: {status.value}")
    print(f"final location: {bb.current_location}")
    print(f"battery: {bb.battery_pct:.1f}%")
    print(f"photos: {bb.photos_taken}")
    print(f"docked: {bb.docked}")
    return 0 if status == Status.SUCCESS else 1


if __name__ == "__main__":
    raise SystemExit(main())
