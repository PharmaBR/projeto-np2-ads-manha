
# tree_logic.py — você edita APENAS este arquivo nesta atividade.

class Node:
    def __init__(self, question, yes=None, no=None):
        """
        Se 'yes' e 'no' forem None, este nó é uma FOLHA e 'question' guarda a decisão final (string).
        Caso contrário, 'question' é o texto da pergunta e 'yes'/'no' são seus filhos.
        """
        self.question = question
        self.yes = yes
        self.no = no

def is_leaf(node):
    return node is not None and node.yes is None and node.no is None

def navigate_tree(node, answers):
    """
    Percorre a árvore a partir de 'node' seguindo a sequência de respostas (lista de strings).
    Cada resposta deve ser 'sim' ou 'não' (aceite 'nao' como 'não').
    Retorna a decisão final (string) quando alcançar uma folha.
    Se a sequência terminar antes de chegar a uma folha, levante ValueError com dica.
    Se alguma resposta for inválida, levante ValueError com mensagem clara.
    >>> # Exemplo (não-executável aqui): navigate_tree(root, ["sim", "não"]) -> "É um pardal/pássaro diurno"
    """
    if node is None:
        raise ValueError("Árvore vazia.")

    if answers is None:
        answers = []

    idx = 0
    while not is_leaf(node):
        if idx >= len(answers):
            raise ValueError("Faltam respostas para concluir a decisão.")

        resp_original = answers[idx]
        idx += 1

        if not isinstance(resp_original, str):
            raise ValueError(f"Resposta inválida (não é string): {resp_original!r}")

        resp = resp_original.strip().lower()
        if resp == 'nao':
            resp = 'não'

        if resp == 'sim':
            node = node.yes
        elif resp == 'não':
            node = node.no
        else:
            raise ValueError(f"Resposta inválida: '{resp_original}' (esperado 'sim' ou 'não').")

        if node is None:
            raise ValueError("Árvore incompleta: filho ausente para a resposta fornecida.")

    return node.question
