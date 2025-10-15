from cozinha.pedidos.pedido import Pedido


class Cozinheiro:

    def __init__(self):
        self.__pedido_atual: Pedido | None = None

    def define_pedido_atual(self, pedido: Pedido) -> None:
        self.__pedido_atual = pedido

    def esta_disponivel(self) -> bool:
        return self.__pedido_atual is None or self.__pedido_atual.foi_concluido()

    def eh_pedido_prioritario(self) -> int:
        return self.__pedido_atual is not None and self.__pedido_atual.eh_prioritario()

    def trabalha(self) -> int:
        """
        Consome 1 unidade de duração do pedido. Retorna 1 se uma atividade foi concluída e 0 do contrário.
        :return:
        """
        self.__pedido_atual.consome_duracao()
        if self.__pedido_atual.foi_concluido():
            self.__pedido_atual = None
            return 1
        return 0

    def __str__(self) -> str:
        pedido = self.__pedido_atual
        return "Ocioso" if self.esta_disponivel() else str(pedido)
