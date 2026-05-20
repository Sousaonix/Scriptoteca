# estruturas de armazenamento utilizadas no sistema

# lista principal contendo todos os livros cadastrados
livros = []

# fila responsável pelos livros que ainda estão pendentes de leitura (FIFO)
fila_pendente = []

# pilha que guarda os livros já concluídos (LIFO)
historico_lidos = []

# lista auxiliar para livros que estão sendo lidos no momento
livros_em_andamento = []

# níveis de prioridade disponíveis
prioridades = (
    "Baixa",
    "Média",
    "Alta"
)

# possíveis estados de leitura
status = (
    "A Ler",
    "Lendo",
    "Lido"
)
