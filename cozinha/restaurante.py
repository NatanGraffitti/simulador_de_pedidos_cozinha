from cozinha.cozinheiro import Cozinheiro
from cozinha.pedidos.pedido import Pedido
from cozinha.pedidos.pedido_normal import PedidoNormal
from cozinha.pedidos.pedido_prioritario import PedidoPrioritario
from cozinha.utils.queue import Queue


class Restaurante:
    """
    Instancia um objeto da classe Restaurante que administra a quantidade de cozinheiros, limite de pedidos na fila, 
    se tem prioridade no atendimento e efetua a contagem dos pedidos recebidos, sendo eles aceitos ou nao.
    """
    def __init__(self, qtd_cozinheiros: int, limite_fila_pedidos: int, limite_prioritario_turno: int = 2) -> None:
        self.__qtd_cozinheiros = qtd_cozinheiros
        self.__cozinheiros = [Cozinheiro() for _ in range(self.__qtd_cozinheiros)]
        self.__limite_fila_pedidos = limite_fila_pedidos

        self.__contador_pedidos_recebidos = 0
        self.__contador_pedidos_rejeitados = 0
        self.__contador_pedidos_concluidos = 0
        self.__contador_total_ocioso = 0

        self.__fila_pedidos_normais = Queue()
        self.__fila_pedidos_prioritarios = Queue()

        self.__limite_prioritario_turno = limite_prioritario_turno

# ---------------------------------------------------- GETTERS E SETTERS ---------------------------------------------------- #
    @property
    def qtd_cozinheiros(self):
        return self.__qtd_cozinheiros
    @qtd_cozinheiros.setter
    def qtd_cozinheiros(self, qtd_cozinheiros):
        self.__qtd_cozinheiros = qtd_cozinheiros

    @property
    def limite_fila_pedidos(self):
        return self.__limite_fila_pedidos
    @limite_fila_pedidos.setter
    def limite_fila_pedidos(self, limite_fila_pedidos):
        self.__limite_fila_pedidos = limite_fila_pedidos

    @property
    def limite_prioritario_turno(self):
        return self.__limite_prioritario_turno
    @limite_prioritario_turno.setter
    def limite_prioritario_turno(self, limite_prioritario_turno):
        self.__limite_prioritario_turno = limite_prioritario_turno

    # abaixo apenas consulta da fila, cozinheiros e dos contadores, sem poder alterar os dados e crashar a aplicacao
    @property
    def cozinheiros(self):
        return self.__cozinheiros
    @property
    def fila_pedidos_prioritarios(self):
        return self.__fila_pedidos_prioritarios
    @property
    def contador_pedidos_recebidos(self):
        return self.__contador_pedidos_recebidos
    @property
    def fila_pedidos_normais(self):
        return self.__fila_pedidos_normais  
    @property
    def contador_pedidos_rejeitados(self):
        return self.__contador_pedidos_rejeitados  
    @property
    def contador_pedidos_concluidos(self):
        return self.__contador_pedidos_concluidos 
    @property
    def total_ocioso(self) -> int:
        return self.__contador_total_ocioso 
    # ------------------------------------------------- FIM DOS GETTERS E SETTERS ------------------------------------------------- #

    def qtd_pedidos_em_andamento(self) -> int:
        return self.fila_pedidos_prioritarios.queue_length() + self.fila_pedidos_normais.queue_length()

    def __novo_pedido(self, fila: Queue, pedido: Pedido) -> None:
        self.__contador_pedidos_recebidos += 1 # aumenta o contador
        if self.pode_receber_pedido(pedido):         # verifica a disponibilidade
            fila.enqueue(pedido)               # interliga com a fila 
        else:
            self.__contador_pedidos_rejeitados += 1

    def novo_pedido(self, pedido: Pedido) -> None:
        if isinstance(pedido, PedidoNormal):   # cria um novo pedido caso o pedido seja normal, se nao prioritario
            fila = self.fila_pedidos_normais
        else:
            fila = self.fila_pedidos_prioritarios
        self.__novo_pedido(fila, pedido)

    def pode_receber_pedido(self, pedido: Pedido) -> bool:
        if self.qtd_pedidos_em_andamento() < self.limite_fila_pedidos:
            return True
        else:
            pedido.registra_rejeitado()
            return False

    def executa_pedidos(self) -> None:
        for idx in range(len(self.cozinheiros)):
            cozinheiro = self.cozinheiros[idx]
            if cozinheiro.esta_disponivel():
                if self.ha_prioritarios_na_fila() and self.pode_iniciar_prioritario():
                    cozinheiro.define_pedido_atual(self.fila_pedidos_prioritarios.dequeue())
                elif self.ha_normais_na_fila():
                    cozinheiro.define_pedido_atual(self.fila_pedidos_normais.dequeue())
                else:
                    cozinheiro.tah_ocioso()
                    self.atualiza_total_ocioso()
            else:
                self.__contador_pedidos_concluidos += cozinheiro.trabalha()

    def pode_iniciar_prioritario(self) -> bool:
        return (
                self.get_qtd_prioritarios_em_andamento() < self.limite_prioritario_turno
        ) or not self.ha_normais_na_fila()

    def __ha_pedido(self, fila_pedidos: Queue) -> bool:
        return fila_pedidos.queue_length() > 0

    def ha_normais_na_fila(self) -> bool:
        return self.__ha_pedido(self.fila_pedidos_normais)

    def ha_prioritarios_na_fila(self) -> bool:
        return self.__ha_pedido(self.fila_pedidos_prioritarios)

    def get_qtd_prioritarios_em_andamento(self) -> int:
        return sum([1 if x.eh_pedido_prioritario() else 0 for x in self.cozinheiros])

    def cozinheiro_que_mais_atendeu(self) -> Cozinheiro | None:
        if not self.cozinheiros:
            return None
        max_atendimentos = max(c.total_individual_atendimentos for c in self.cozinheiros) # percorre os totais de atendimentos de cada cozinheiro e retorna o maior
        cozinheiros_com_max = [c for c in self.cozinheiros if c.total_individual_atendimentos == max_atendimentos] # compara cada um para ver se alguem tem total =
        
        if len(cozinheiros_com_max) ==1:
            return cozinheiros_com_max[0]
        else:
            return None

    def atualiza_total_ocioso(self) -> None:
        self.__contador_total_ocioso = sum(cozinheiro.contador_ocioso for cozinheiro in self.__cozinheiros)

    def imprimir_status(self) -> None:
        print('Fila pedidos normais: ', self.fila_pedidos_normais)
        print('Fila pedidos prioritários: ', self.fila_pedidos_prioritarios)
        print(" ")
        print("=== STATUS DOS COZINHEIROS ===")
        print(" ")
        for i, cozinheiro in enumerate(self.cozinheiros, start=1):
            print(f"Cozinheiro {i}: {cozinheiro}")
        fila_em_uso = self.qtd_pedidos_em_andamento()
        print(" ")
        print(f'Limite fila pedidos: {fila_em_uso}/{self.limite_fila_pedidos}')
        print('---------------------------------')
        print(" ")
        print('Pedidos recebidos: ', self.__contador_pedidos_recebidos)
        print('Pedidos rejeitados: ', self.__contador_pedidos_rejeitados)
        print('Pedidos concluidos: ', self.__contador_pedidos_concluidos)
        print('Total de tempo ocioso dos cozinheiros: ', self.__contador_total_ocioso)
        print(" ")
        print(f"O total de pedidos recebidos que puderam ser feitos foi: {Pedido._conta_total_recebidos}, sendo entre eles: {PedidoNormal._total_normal} {'normal ' if PedidoNormal._total_normal == 1 else 'normais '} "
              f"e {PedidoPrioritario._total_prioritarios} {'foi prioritário' if PedidoPrioritario._total_prioritarios == 1 else 'foram prioritários'}.")
        
        print(f"Desse total: {PedidoNormal._concluidos} {'foi pedido normal concluido' if PedidoNormal._concluidos == 1 else 'foram pedidos normais concluidos'} e "
              f"{PedidoNormal._rejeitados} {'foi rejeitado' if PedidoNormal._rejeitados == 1 else 'que foram rejeitados'}. ")
            
        print(f"Dos prioritarios, {PedidoPrioritario._concluidos} {'foi concluido' if PedidoPrioritario._concluidos == 1 else 'foram concluidos'} e "
              f"{PedidoPrioritario._rejeitados} {'foi rejeitado' if PedidoPrioritario._rejeitados == 1 else 'foram rejeitados'}.")
        
        print(" ")
        mais_ativo = self.cozinheiro_que_mais_atendeu()
        if mais_ativo is not None:
            print(f"O atendente que mais atendeu foi o {mais_ativo.id}, "
                f"seu total foi de {mais_ativo.total_individual_atendimentos} atendimentos!")
        else:
            print("Houve empate entre os que mais atenderam.")

    def impressao_final(self) -> None:
        pedidos_tabela = [
            ["", "TOTAL", "NORMAL", "PRIORITARIOS"],
            ["Total Recebidos", Pedido._conta_total_recebidos, PedidoNormal._total_normal, PedidoPrioritario._total_prioritarios],
            ["Total Rejeitados", Pedido._conta_total_rejeitados, PedidoNormal._rejeitados, PedidoPrioritario._rejeitados],
            ["Total Concluídos", Pedido._conta_total_concluidos, PedidoNormal._concluidos, PedidoPrioritario._concluidos]
        ]
        print(" ")
        print(" ========= Tabelas com estatísticas Finais ========= ")
        print(" ")

        # calcula quantos caracteres cada coluna precisa p/ que todas as celulas caibam e a tabela fique alinhada:
        larguras_colunas = [max(len(str(linha[i])) for linha in pedidos_tabela) for i in range(len(pedidos_tabela[0]))]
        """ cria uma lista que recebe os tamanhos das strings, percorrendo todos os indices das linhas, conta a quantidade de caracteres de cada 
        um e add na lista, ve com max qual o maior e com base nisso mantem o tamanho padronizado na hora de imprimir a tabela ficar tudo alinhado.
        """

        linha_sep = "-" * (sum(larguras_colunas) + len(larguras_colunas)*3 + 1)  # linha de separacao com 3 espaços para " | " e 1 extra
        print(linha_sep)

        # percorre cada linha da tabela e fornece um indice i (enumerate) que comeca em 0 e aumenta a cada linha i=0 == primeira linha e conteudo, ...
        for i, linha in enumerate(pedidos_tabela):
            print("| " + " | ".join(
                str(celula).ljust(larguras_colunas[idx])  # converte tudo pra string caso nao seja, ljust alinha o texto a esquerda em espaco fixo 
                for idx, celula in enumerate(linha)) + " |")
            if i == 0:  # separa cabeçalho
                print(linha_sep)
        print(linha_sep) 

        print(52*"_")
        print(" ")

    def impressao_final2(self) -> None:
        pedidos_tabela = [
            ["Cozinheiros", "Tempo total ocioso", "Pedidos concluídos"]
        ]
        for cozinheiro in self.cozinheiros:
            pedidos_tabela.append([
                cozinheiro.id,  
                cozinheiro.contador_ocioso,  
                cozinheiro.total_individual_atendimentos  
            ])

        larguras_colunas = [max(len(str(linha[i])) for linha in pedidos_tabela) for i in range(len(pedidos_tabela[0]))]

        linha_sep = "-" * (sum(larguras_colunas) + len(larguras_colunas)*3 + 1)  
        print(linha_sep)

        for i, linha in enumerate(pedidos_tabela):
            print("| " + " | ".join(str(celula).ljust(larguras_colunas[idx]) for idx, celula in enumerate(linha)) + " |") 
            if i == 0:  
                print(linha_sep)
        print(linha_sep)
