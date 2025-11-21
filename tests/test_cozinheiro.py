from cozinha.cozinheiro import Cozinheiro
from cozinha.pedidos.pedido_normal import PedidoNormal
from cozinha.pedidos.pedido_prioritario import PedidoPrioritario

"""
Aqui estao os testes da classe cozinheiro.
"""

# verifica se cozinheiro novo esta disponivel e se o ociosometro esta zerado
def test_cozinheiro_esta_disponivel_inicialmente():
    cozinheiro = Cozinheiro()
    
    assert cozinheiro.esta_disponivel() == True
    assert cozinheiro.contador_ocioso == 0
    assert cozinheiro.total_individual_atendimentos == 0


# atribui um pedido normal, testa disponibilidade durante o trabalho 
def test_define_pedido_atual_e_trabalha():
    cozinheiro = Cozinheiro()
    pedido = PedidoNormal(1)
    cozinheiro.define_pedido_atual(pedido)
    resultado = cozinheiro.trabalha()

    assert cozinheiro.esta_disponivel() == True
    assert resultado == 1
    assert cozinheiro.total_individual_atendimentos == 1


# testa se tah_ocioso incrementa certino o ociosometro
def test_tah_ocioso_incrementa_contador():
    cozinheiro = Cozinheiro()
    cozinheiro.tah_ocioso()
    assert cozinheiro.contador_ocioso == 1
    cozinheiro.tah_ocioso()
    assert cozinheiro.contador_ocioso == 2


# atribui um prioritario e finaliza para ver se o atendimento foi contabilizado
def test_trabalha_com_pedido_prioritario():
    cozinheiro = Cozinheiro()
    pedido = PedidoPrioritario(1)
    cozinheiro.define_pedido_atual(pedido)
    resultado = cozinheiro.trabalha()
    
    assert resultado == 1
    assert cozinheiro.eh_pedido_prioritario() == False
    assert cozinheiro.eh_pedido_normal() == False    
    assert cozinheiro.total_individual_atendimentos == 1
