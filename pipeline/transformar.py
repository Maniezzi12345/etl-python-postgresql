from decimal import Decimal

def resumo_por_vendedor(rows):
    resumo = {}
    for vendedor in rows:
        pessoa = vendedor[0]
        valor  = vendedor[1]
        if pessoa not in resumo:
            resumo[pessoa] = {"quantidade": 0, "valor": Decimal("0.00")}
        resumo[pessoa]["quantidade"] += 1
        resumo[pessoa]["valor"]      += valor
    return resumo


def resumo_por_regiao(rows):
    resumo = {}
    for vendedor in rows:
        regiao = vendedor[2]
        valor  = vendedor[1]
        if regiao not in resumo:
            resumo[regiao] = {"quantidade": 0, "valor": Decimal("0.00")}
        resumo[regiao]["quantidade"] += 1
        resumo[regiao]["valor"]      += valor
    return resumo


def top_vendedor(resumo):
    nome_top  = None
    valor_top = 0
    for nome, dados in resumo.items():
        if dados["valor"] > valor_top:
            valor_top = float(dados["valor"])
            nome_top  = nome
    return f"Top vendedor: {nome_top} — R$ {valor_top:.2f}"