from cozinha.pedidos.pedido import Pedido

class PedidoPrioritario(Pedido):
    _total_prioritarios = 0
    _concluidos = 0
    _rejeitados = 0

    def __init__(self, duracao_pedido: int) -> None:
        super().__init__(duracao_pedido, Pedido.TIPO_PRIORITARIO)
        PedidoPrioritario.incrementar_total_prioritarios()

    """
    Controle de fluxo individual com base na incrementacao da classe pai.
    Aumenta a contagem caso seja chamada.
    """

    @classmethod
    def acessa_total_prioritarios(cls):
        return cls._total_prioritarios
    @classmethod
    def incrementar_total_prioritarios(cls):
        cls._total_prioritarios +=1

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
        PedidoPrioritario.incrementar_total_concluidos()

    def incrementa_rejeitados(self):
        PedidoPrioritario.incrementar_total_rejeitados()
