

# Scriptoteca: Sistema de Biblioteca Pessoal

A Scriptoteca é um sistema de gerenciamento de livros desenvolvido em Python com o objetivo de auxiliar no cadastro, organização e acompanhamento de leituras pessoais. O projeto utiliza estruturas de dados estudadas em sala, como listas, filas, pilhas, dicionários e tuplas.

Integrantes:
- Nayra Costa Sousa
- Andrey Henrique dos Santos Oliveira
- Felipe Ryan Ribeiro Oliveira

Período: Diurno


# Conceitos Utilizados no Projeto

## Fila — FIFO (First In, First Out)

A fila segue o conceito “primeiro a entrar, primeiro a sair”. Isso significa que o primeiro elemento inserido será também o primeiro removido.

No Python, a fila pode ser simulada utilizando listas com os métodos `.append()` e `.pop(0)`.

No sistema, a fila é usada para controlar os livros que ainda estão pendentes de leitura, respeitando a ordem em que foram cadastrados.

### Exemplo no código

```python
fila_pendente.append(novo_livro)  # adiciona item no final da fila
fila_pendente.pop(0)              # remove o primeiro item
````

---

## Pilha — LIFO (Last In, First Out)

A pilha funciona no modelo “último a entrar, primeiro a sair”. O elemento mais recente inserido será o primeiro acessado.

Em Python, isso pode ser implementado com listas utilizando `.append()` para inserir elementos e `.pop()` ou `reversed()` para acessar os itens na ordem inversa.

Dentro do projeto, a pilha é utilizada para armazenar o histórico de livros concluídos.

### Exemplo no código

```python
historico_lidos.append(livro)

for livro in reversed(historico_lidos):
    print(livro)
```

---

## Dicionários

Cada livro cadastrado é armazenado em um dicionário, permitindo organizar as informações em formato de chave e valor.

Essa estrutura facilita o acesso aos dados e deixa o código mais organizado.

### Exemplo

```python
livro = {
    "id": 1,
    "nome_livro": "Coraline",
    "autor": "Neil gaiman",
    "ano": "2002",
    "genero": "Terror infantojuvenil","Fantasia Sombria"
    "status": " Lendo",
    "prioridade": "média"
}
```

---

## Listas e Tuplas

As listas são utilizadas para armazenar dados que podem sofrer alterações durante a execução do sistema, como os livros cadastrados.

As tuplas armazenam informações fixas, como os tipos de status e prioridades disponíveis no sistema.

### Exemplo

```python
# listas
livros = []
fila_pendente = []

# tuplas
status = ("A Ler", "Lendo", "Lido")
prioridades = ("Baixa", "Média", "Alta")
```

---

## Organização do Projeto

O sistema foi dividido em diferentes arquivos para melhorar a organização do código e facilitar futuras manutenções.

```text
dados.py
→ responsável pelas estruturas de dados do sistema

tarefas.py
→ contém as funcionalidades principais

utils.py
→ funções auxiliares e elementos visuais

main.py
→ arquivo principal de execução do programa
```

---

# Como Executar o Sistema

Para executar o projeto, é necessário possuir o Python instalado no computador.

## Requisitos

* Python 3.10 ou superior
* Não é necessário instalar bibliotecas externas

## Execução

1. Baixe os arquivos do projeto
2. Abra o terminal na pasta do sistema
3. Execute o comando:

```bash
python main.py
```

Após isso, o menu principal será exibido no terminal.

---

# Funcionalidades do Sistema

## Funcionalidades principais

* Cadastro de livros com:

  * título
  * autor
  * ano de publicação
  * gênero
  * prioridade

* Exibição completa dos livros cadastrados

* Atualização de status dos livros:

  * A Ler
  * Lendo
  * Lido

* Busca de livros por:

  * título
  * autor

* Implementação de fila FIFO para livros pendentes

* Implementação de pilha LIFO para histórico de livros concluídos

---

## Funcionalidades extras

* Pesquisa de livros por gênero

* Quantidade de livros por status:

  * A Ler
  * Lendo
  * Lido

---

# Experiência e Aprendizados

Durante o desenvolvimento do projeto, o grupo encontrou desafios principalmente na implementação das pesquisas de livros, já que foi necessário percorrer listas e comparar textos digitados pelo usuário.

Outro ponto importante foi organizar corretamente as estruturas de dados utilizadas, garantindo que fila e pilha funcionassem conforme os conceitos estudados.

Além disso, o projeto contribuiu para o aprendizado sobre:

* modularização em Python
* organização de funções
* construção de menus interativos
* manipulação de listas e dicionários
* aplicação prática de estruturas de dados

A experiência ajudou a fortalecer a lógica de programação e mostrou como os conceitos teóricos podem ser aplicados na criação de um sistema funcional.

# Scriptoteca
Projeto de Biblioteca pessoal desenvolvida pelo Python, onde você pode armazenar ou listar livros
 cb1b8cd6c39bb02b77a859d98ccc959f0d77025e
