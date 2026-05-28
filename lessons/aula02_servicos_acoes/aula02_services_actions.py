#!/usr/bin/env python3
import time

import rclpy
from example_interfaces.action import Fibonacci
from example_interfaces.srv import AddTwoInts
from rclpy.action import ActionServer
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node


class AddServiceNode(Node):
    def __init__(self) -> None:
        super().__init__("aula02_add_service")
        # Este service soma dois inteiros; trocar o tipo da interface muda o contrato com o cliente.
        self.srv = self.create_service(AddTwoInts, "aula02/add", self.on_add)
        self.get_logger().info("Service pronto em /aula02/add")

    def on_add(self, request: AddTwoInts.Request, response: AddTwoInts.Response):
        # Service eh resposta imediata: o cliente envia e o servidor devolve um unico resultado.
        response.sum = request.a + request.b
        self.get_logger().info(f"Servico: {request.a} + {request.b} = {response.sum}")
        return response


class FibonacciActionNode(Node):
    def __init__(self) -> None:
        super().__init__("aula02_fibonacci_action")
        # O action server permite feedback e cancelamento durante a execucao.
        self._action_server = ActionServer(
            self, Fibonacci, "aula02/fibonacci", self.execute_callback
        )
        self.get_logger().info("Action server pronto em /aula02/fibonacci")

    def execute_callback(self, goal_handle):
        # O pedido do cliente define quantos termos a sequencia deve produzir.
        order = goal_handle.request.order
        feedback = Fibonacci.Feedback()
        feedback.sequence = [0, 1]

        for i in range(1, max(order, 1)):
            if goal_handle.is_cancel_requested:
                # Se o cliente cancelar, devolvemos a sequencia parcial construida ate aqui.
                goal_handle.canceled()
                result = Fibonacci.Result()
                result.sequence = feedback.sequence
                return result

            # Cada iteracao calcula o proximo termo e publica feedback intermediario.
            feedback.sequence.append(feedback.sequence[i] + feedback.sequence[i - 1])
            goal_handle.publish_feedback(feedback)
            # Reduzir este valor deixa o feedback mais rapido; aumentar deixa a demo mais lenta.
            time.sleep(0.2)

        goal_handle.succeed()
        # Ao final, a action devolve a sequencia completa para o cliente usar no proximo passo.
        result = Fibonacci.Result()
        result.sequence = feedback.sequence
        return result


def main() -> None:
    rclpy.init()
    # Service e action rodam juntos no mesmo executor para simplificar a aula.
    add_node = AddServiceNode()
    fib_node = FibonacciActionNode()
    executor = MultiThreadedExecutor()
    executor.add_node(add_node)
    executor.add_node(fib_node)

    try:
        executor.spin()
    except KeyboardInterrupt:
        pass
    finally:
        add_node.destroy_node()
        fib_node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
