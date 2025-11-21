class Pedido:
    TIPO_NORMAL = "N"
    TIPO_PRIORITARIO = "P"

    _conta_total_recebidos = 0
    _conta_total_rejeitados = 0
    _conta_total_concluidos = 0

    def __init__(self, duracao_pedido: int, tipo_pedido: str) ->None:
        """
        Classe pai que faz o controle do fluxo de atendimentos da aplicacao e das incrementacoes 
        das filhas, pedido_normal ou pedido_prioritario.
        """
        self.__duracao_pedido = duracao_pedido
        self.__tipo_pedido = tipo_pedido
        Pedido.incrementar_total_recebidos()

# --------------------- Metodos de classe (getters/incrementadores) --------------------- #
    """
    Esses metodos de classe fazem a incrementacao da classe pai e das filhas, quando um obj 
    e instanciado aumenta o contador desta para ser o total e chama a respectiva classe
    filha a fim de aumentar +1 na contagem dela.
    """
    @classmethod 
    def acessa_metodo_total_pedidos(cls) -> None:
        return Pedido._conta_total_recebidos 
    @classmethod
    def incrementar_total_recebidos(cls) -> int: 
        Pedido._conta_total_recebidos += 1

    @classmethod 
    def acessa_metodo_total_rejeitados(cls) -> None:
        return Pedido._conta_total_rejeitados 
    @classmethod
    def incrementar_total_rejeitados(cls) -> int: 
        cls._conta_total_rejeitados += 1    

    @classmethod 
    def acessa_metodo_total_concluidos(cls) -> None:
        return Pedido._conta_total_concluidos 
    @classmethod
    def incrementar_total_concluidos(cls) -> int: 
        cls._conta_total_concluidos += 1

    """ Registra no total da classe pai e depois chama a filha para ela definir se rejeitado / concluido e normal ou prioritario """
    def registra_rejeitado(self) -> None:
        Pedido.incrementar_total_rejeitados()
        self.incrementa_rejeitados() # chama o metodo da classe filha
    def incrementa_rejeitados(self) -> None: # metodo placeholder que atribui a responsabilidade para as filhas implementarem a logica 
        pass

    def registra_concluido(self) -> None:
        Pedido.incrementar_total_concluidos()
        self.incrementa_concluidos()
    def incrementa_concluidos(self) -> None:
        pass
        
   # ----------------------------------------------------------------------------------------- #

    def consome_duracao(self) -> None:
        self.__duracao_pedido -= 1

    def foi_concluido(self) -> bool:
        return self.__duracao_pedido == 0

    def foi_rejeitado(self) -> bool:
        return self.__duracao_pedido < 0
    
    def duracao(self) -> int:
        return self.__duracao_pedido

    def eh_prioritario(self) -> bool:
        return self.__tipo_pedido == Pedido.TIPO_PRIORITARIO

    def eh_normal(self) -> bool:
        return self.__tipo_pedido == Pedido.TIPO_NORMAL

    def __str__(self) -> str:
        return f"{self.__duracao_pedido}{self.__tipo_pedido}"
    
