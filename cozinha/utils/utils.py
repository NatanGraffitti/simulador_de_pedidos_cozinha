class Utils:
    """
    Faz a limpeza do terminal a cada nova saida, sendo no SO windows, linux ou MACos
    """
    @staticmethod
    def clear_screen():
        import os
        os.system('cls' if os.name == 'nt' else 'clear')
