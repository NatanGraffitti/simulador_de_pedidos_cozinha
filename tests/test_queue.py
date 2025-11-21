from cozinha.utils.queue import Queue

"""
Aqui estao os testes da fila.
"""

# verifica se a fila criada esta vazia
def test_fila_vazia():
    fila = Queue()
    
    assert fila.is_empty() == True
    assert fila.queue_length() == 0
    assert fila.first_value() is None


# coloca um elemento na fila e ve se foi adicionado
def test_enfileirar():
    fila = Queue()
    fila.enqueue(10)

    assert fila.is_empty() == False
    assert fila.queue_length() == 1
    assert fila.first_value() == 10


# remove um elemento e ve se ficou vazia
def test_desenfileirar():
    fila = Queue()
    fila.enqueue(20)
    valor = fila.dequeue()

    assert valor == 20
    assert fila.is_empty() == True
    assert fila.queue_length() == 0


# add varios elementos e ve o tamanho e primeiro valor
def test_enfileirar_varios():
    fila = Queue()
    fila.enqueue(1)
    fila.enqueue(2)
    fila.enqueue(3)

    assert fila.queue_length() == 3
    assert fila.first_value() == 1
