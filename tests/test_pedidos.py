import pytest
from cozinha.pedidos.pedido import Pedido
from cozinha.pedidos.pedido_normal import PedidoNormal
from cozinha.pedidos.pedido_prioritario import PedidoPrioritario

"""
Aqui e onde estao os testes para as classes pedido, normal e prioritario.
Essa primeira e uma funcao do pytest que roda antes de iniciar os testes por garantia
zerando tudo para evitar que os resultados anteriores possam influenciar nos novos.
"""

# zera os testes
@pytest.fixture(autouse=True)
def resetar_contadores():                       
    Pedido._conta_total_recebidos = 0
    Pedido._conta_total_rejeitados = 0
    Pedido._conta_total_concluidos = 0

    PedidoNormal._total_normal = 0
    PedidoNormal._concluidos = 0
    PedidoNormal._rejeitados = 0

    PedidoPrioritario._total_prioritarios = 0
    PedidoPrioritario._concluidos = 0
    PedidoPrioritario._rejeitados = 0


# Teste 1 - Cria pedidos e verifica se os tipos estao corretos
def test_criacao_pedidos():
    normal = PedidoNormal(5)
    prioritario = PedidoPrioritario(3)
    
    assert normal.eh_normal() == True
    assert prioritario.eh_prioritario() == True


# Teste 2 - Verifica se o pedido reduz a duração corretamente
def test_duracao_pedido():
    pedido = PedidoNormal(2)
    pedido.consome_duracao()

    assert pedido.duracao() == 1 


# Teste 3 - Verifica se o pedido é concluído quando chega a zero
def test_conclusao_pedido():
    pedido = PedidoNormal(1)
    pedido.consome_duracao()

    assert pedido.foi_concluido() == True
    assert pedido.foi_rejeitado() == False



