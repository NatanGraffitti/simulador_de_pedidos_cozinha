class Node:
    """
    Instancia um objeto da classe Node para ser usado na fila
    """
    def __init__(self, value):
        self.__value = value
        self.__next = None

    @property
    def value(self):
        return self.__value
    @property
    def next(self):
        return self.__next
    @next.setter
    def next(self, node):
        self.__next = node

class Queue:
    """
    Instancia um objeto da classe Queue para poder organizar a fila de Nodes
    """
    def __init__(self):
        self.__head = None  # Referência para o início da fila
        self.__tail = None  # Referência para o final da fila
        self.__length = 0  # Contador para o tamanho da fila

    @property
    def head(self):
        return self.__head
    @property
    def tail(self):
        return self.__tail
    @property
    def length(self):
        return self.__length

    def __str__(self) -> str:
        valores = []
        current = self.__head
        while current:
            valores.append(str(current.value))
            current = current.next
        return " -> ".join(valores)

    def enqueue(self, value) -> None:
        novo_no = Node(value)  # Cria um novo nó
        if self.is_empty():
            self.__head = self.__tail = (
                novo_no  # Se estiver vazia, o nó é tanto a cabeça quanto a cauda
            )
        else:
            self.__tail.next = novo_no  # O nó atual da cauda aponta para o novo nó
            self.__tail = novo_no  # O novo nó se torna a cauda
        self.__length += 1

    def dequeue(self):
        if self.is_empty():
            return None
        value = self.__head.value  # Armazena o value do nó que está na cabeça
        self.__head = self.__head.next  # Atualiza a cabeça para o próximo nó
        if (
                self.__head is None
        ):  # Se a cabeça for None, a fila está vazia e a cauda também deve ser None
            self.__tail = None
        self.__length -= 1
        return value

    def is_empty(self) -> bool:
        return self.__head is None

    def first_value(self):
        if self.is_empty():
            print("A fila está vazia.")
            return None
        return self.__head.value

    def queue_length(self) -> int:
        return self.__length
