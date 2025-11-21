from cozinha.pedidos.pedido import Pedido

class Cozinheiro:
    _contador_id = 0

    """
    Instancia um objeto da classe Cozinheiro com definicao do pedido, contagem de ociosidade e disponibilidade, tudo individualmente.
    """
    def __init__(self):
        Cozinheiro._contador_id += 1
        self.id = Cozinheiro._contador_id
        self.__pedido_atual: Pedido | None = None
        self.__contador_ocioso: int = 0
        self.__total_individual_atendimentos: int = 0

    def define_pedido_atual(self, pedido: Pedido) -> None:
        self.__pedido_atual = pedido

    @property
    def contador_ocioso(self)-> int:
        return self.__contador_ocioso

    @property
    def total_individual_atendimentos(self) -> int:
        return self.__total_individual_atendimentos

    def esta_disponivel(self) -> bool:
        return self.__pedido_atual is None or self.__pedido_atual.foi_concluido()

    def eh_pedido_prioritario(self) -> int:
        return self.__pedido_atual is not None and self.__pedido_atual.eh_prioritario()

    def eh_pedido_normal(self):
        return self.__pedido_atual is not None and self.__pedido_atual.eh_normal()

    def trabalha(self) -> int:
        """
        Consome 1 unidade de duração do pedido. Retorna 1 se uma atividade foi concluída e 0 do contrário.
        Contem o incrementador do contador individual de atendimentos aqui.
        """
        self.__pedido_atual.consome_duracao()
        if self.__pedido_atual.foi_concluido():
            self.__pedido_atual.registra_concluido()
            self.__total_individual_atendimentos += 1
            self.__pedido_atual = None
            return 1
        return 0

    def tah_ocioso(self) -> int:
        if self.__pedido_atual is None or self.__pedido_atual.foi_concluido():
            self.__contador_ocioso +=1

    def __str__(self) -> str:
        if self.esta_disponivel():
            status = "Ocioso"
        else:
            status = f"Trabalhando em {self.__pedido_atual}"

        return f"Cozinheiro {self.id} status: {status} | Atendimentos individuais realizados: {self.__total_individual_atendimentos} | Vezes ocioso durante o atendimento: {self.__contador_ocioso}"
