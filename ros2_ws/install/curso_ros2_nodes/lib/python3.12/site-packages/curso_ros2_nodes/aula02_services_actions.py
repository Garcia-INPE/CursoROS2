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
        # Service simples para comparar com action na mesma aula.
        self.srv = self.create_service(AddTwoInts, "aula02/add", self.on_add)
        self.get_logger().info("Service pronto em /aula02/add")

    def on_add(self, request: AddTwoInts.Request, response: AddTwoInts.Response):
        # Resposta imediata: soma dois inteiros e devolve ao cliente.
        response.sum = request.a + request.b
        self.get_logger().info(f"Servico: {request.a} + {request.b} = {response.sum}")
        return response


class FibonacciActionNode(Node):
    def __init__(self) -> None:
        super().__init__("aula02_fibonacci_action")
        # Action server com feedback para mostrar diferenca entre service e action.
        self._action_server = ActionServer(
            self, Fibonacci, "aula02/fibonacci", self.execute_callback
        )
        self.get_logger().info("Action server pronto em /aula02/fibonacci")

    def execute_callback(self, goal_handle):
        # order define quantos termos serao calculados na sequencia.
        order = goal_handle.request.order
        feedback = Fibonacci.Feedback()
        feedback.sequence = [0, 1]

        for i in range(1, max(order, 1)):
            if goal_handle.is_cancel_requested:
                # Em cancelamento, devolve resultado parcial.
                goal_handle.canceled()
                result = Fibonacci.Result()
                result.sequence = feedback.sequence
                return result

            # Publica progresso a cada novo termo.
            feedback.sequence.append(feedback.sequence[i] + feedback.sequence[i - 1])
            goal_handle.publish_feedback(feedback)
            # Pequena pausa para tornar o feedback observavel em sala.
            time.sleep(0.2)

        goal_handle.succeed()
        # Resultado final quando a meta termina sem cancelamento.
        result = Fibonacci.Result()
        result.sequence = feedback.sequence
        return result


def main() -> None:
    rclpy.init()
    # Service e action compartilham o mesmo executor na aula.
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
