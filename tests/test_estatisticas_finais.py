from cozinha.restaurante import Restaurante
from cozinha.pedidos.pedido_normal import PedidoNormal
from cozinha.pedidos.pedido_prioritario import PedidoPrioritario

"""
Aqui estao os testes das tabelas de estatisticas que aparecem no fim, depois
que o usuario digita S para sair e a aplicao e finalizada.
"""

# ve se os contadores estao incrementando corretamente os recebidos, rejeitados e concluidos
def test_total_pedidos_recebidos_rejeitados_concluidos():
    restaurante = Restaurante(qtd_cozinheiros=2, limite_fila_pedidos=2)
    pedido1 = PedidoNormal(1)
    pedido2 = PedidoNormal(1)
    pedido3 = PedidoPrioritario(1)
    pedido4 = PedidoPrioritario(1)
    restaurante.novo_pedido(pedido1)
    restaurante.novo_pedido(pedido2)
    restaurante.novo_pedido(pedido3)
    restaurante.novo_pedido(pedido4)
    restaurante.executa_pedidos()
    restaurante.executa_pedidos()

    assert restaurante.contador_pedidos_recebidos == 4
    assert restaurante.contador_pedidos_rejeitados == 1
    assert restaurante.contador_pedidos_concluidos >= 2

# verifica se o metodo cozinheiro_que_mais_Atendeu retorna corretamente e se tem ao menos 1 atendimento
def test_cozinheiro_mais_ativo():
    restaurante = Restaurante(qtd_cozinheiros=2, limite_fila_pedidos=5)
    pedido1 = PedidoNormal(1)
    pedido2 = PedidoPrioritario(1)
    restaurante.novo_pedido(pedido1)
    restaurante.novo_pedido(pedido2)
    restaurante.executa_pedidos()
    restaurante.executa_pedidos()
    mais_ativo = restaurante.cozinheiro_que_mais_atendeu()

    assert mais_ativo is not None
    assert mais_ativo.total_individual_atendimentos >= 1

# verifica se os cozinheiros registram certinho o tempo ocioso e incrementam corretamente quando tem ciclo sem pedidos
def test_tempo_ocioso_cozinheiros():
    restaurante = Restaurante(qtd_cozinheiros=2, limite_fila_pedidos=5)
    restaurante.executa_pedidos()
    for c in restaurante.cozinheiros:

        assert c.contador_ocioso >= 1
