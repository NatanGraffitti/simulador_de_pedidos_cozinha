from cozinha.pedidos.pedido import Pedido

class PedidoNormal(Pedido):
    _total_normal = 0
    _concluidos = 0
    _rejeitados = 0

    def __init__(self, duracao_pedido: int) -> None:
        super().__init__(duracao_pedido, Pedido.TIPO_NORMAL)
        PedidoNormal.incrementar_total_normal()

    """
    Controle de fluxo individual com base na incrementacao da classe pai.
    Aumenta a contagem caso seja chamada.
    """

    @classmethod
    def acessa_total_normal(cls):
        return cls._total_normal
    @classmethod
    def incrementar_total_normal(cls):
        cls._total_normal +=1

    @classmethod
    def acessa_concluidos(cls):
        return cls._concluidos
    @classmethod
    def incrementar_total_concluidos(cls):
        cls._concluidos +=1

    @classmethod
    def acessa_total_rejeitados(cls):
        return cls._rejeitados
    @classmethod
    def incrementar_total_rejeitados(cls):
        cls._rejeitados +=1

    def incrementa_concluidos(self):
        PedidoNormal.incrementar_total_concluidos()

    def incrementa_rejeitados(self):
        PedidoNormal.incrementar_total_rejeitados()
