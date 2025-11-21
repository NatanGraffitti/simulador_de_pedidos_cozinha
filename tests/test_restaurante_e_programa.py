from cozinha.restaurante import Restaurante
from cozinha.pedidos.pedido_normal import PedidoNormal
from cozinha.pedidos.pedido_prioritario import PedidoPrioritario

"""
Aqui estao os testes das classes programa e restaurante.
"""

# cria um restaurante e efetua pedidos normais para verificar o funcionamento da fila
def test_receber_pedido_normal():
    restaurante = Restaurante(qtd_cozinheiros=2, limite_fila_pedidos=5)
    pedido = PedidoNormal(1)
    restaurante.novo_pedido(pedido)

    assert restaurante.fila_pedidos_normais.queue_length() == 1
    assert restaurante.contador_pedidos_recebidos == 1
    assert restaurante.contador_pedidos_rejeitados == 0


# o mesmo com pedidos prioritarios
def test_receber_pedido_prioritario():
    restaurante = Restaurante(qtd_cozinheiros=2, limite_fila_pedidos=5)
    pedido = PedidoPrioritario(1)
    restaurante.novo_pedido(pedido)

    assert restaurante.fila_pedidos_prioritarios.queue_length() == 1
    assert restaurante.contador_pedidos_recebidos == 1
    assert restaurante.contador_pedidos_rejeitados == 0


# testa para ver se o restaurante aceita mais pedidos que o limite
def test_rejeitar_pedido_quando_fila_cheia():
    restaurante = Restaurante(qtd_cozinheiros=1, limite_fila_pedidos=1)
    pedido1 = PedidoNormal(1)
    pedido2 = PedidoNormal(1)
    restaurante.novo_pedido(pedido1)
    restaurante.novo_pedido(pedido2)

    assert restaurante.fila_pedidos_normais.queue_length() == 1
    assert restaurante.contador_pedidos_recebidos == 2
    assert restaurante.contador_pedidos_rejeitados == 1


# ve se os pedidos sao atendidos corretamente
def test_executar_pedidos():
    restaurante = Restaurante(qtd_cozinheiros=1, limite_fila_pedidos=5)
    pedido = PedidoNormal(1)
    restaurante.novo_pedido(pedido)
    restaurante.executa_pedidos()
    restaurante.executa_pedidos()


    assert restaurante.cozinheiros[0].total_individual_atendimentos == 1
    assert restaurante.fila_pedidos_normais.queue_length() == 0