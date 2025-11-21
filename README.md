# Sistema de Restaurante - Automação de Cozinha

## Requisitos:
- Python>==3.13.7

# Descrição do funcionamento:
Esta é uma automação de cozinha comercial que controla o fluxo de pedidos em relação ao tempo de preparo e à quantidade de atendimentos em execução.
O sistema implementa uma priorização, pedidos específicos possuem preferência no andamento, mas somente dois pedidos simultâneos. Quando atingido o 
limite de pedidos simultâneos, novos pedidos aguardam até que os em andamento sejam concluídos.

Além desse gerenciamento o sistema contém métricas de desempenho:

- Total de pedidos recebidos, concluídos e rejeitados;
- Quantidade de pedidos normais e prioritários processados;
- Tempo de ociosidade dos atendentes (cozinheiros);
- Identificação do cozinheiro que mais atendeu;
- Estatísticas individuais de desempenho de cada cozinheiro.

Com isto é possível então ter um melhor controle da equipe e da produção.

# Funcionamento da aplicação:

- Pedidos podem ser adicionados como Normais (N) ou Prioritários (P)
- Executar pedidos com (E)
- Sair do sistema com (S), exibindo o relatório final

O relatório final apresenta uma tabela com estatísticas gerais e por cozinheiro.

# Funcionamento dos testes:

Com a utilização do pytest para testes unitários, ao rodar essa biblioteca, ela procura nos arquivos as funções que possuem test_ e quando encontra
simula as entradas do usuário e executa dentro dos arquivos essas funções, cada assert é uma verificação, se retornar True significa que o teste 
passou, do contrário algo no código está retornando diferente. O que espera-se no fim como retorno é algo do tipo:

    ===================== test session starts =====================
    collected 1 items

    --> tests/test_pedido_X.py::test_criacao_ex PASSED
    ====================== 1 passed in 0.02s ======================


# Para iniciar, execute no terminal os seguintes passos:

```bash
# instale as dependências:
pip install -r requirements.txt

# após isso, para rodar o sistema:
python main.py

# para rodar os testes:
pytest -v
```