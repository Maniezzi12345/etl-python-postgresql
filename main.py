import csv
from Banco.conexao import conectar
from pipeline.transformar import resumo_por_vendedor, resumo_por_regiao, top_vendedor

# conecta no banco
conn   = conectar()
cursor = conn.cursor()

# extrai dados com SQL
cursor.execute("""
    SELECT
        C.nome,
        V.valor,
        V.regiao
    FROM clientes AS C
    JOIN vendas AS V ON C.id_cliente = V.id_cliente
    WHERE V.status = 'pago'
    ORDER BY C.nome
""")

rows = cursor.fetchall()
cursor.close()
conn.close()

# processa

vendedor = resumo_por_vendedor(rows)
print("DEBUG:", vendedor)  # ← adiciona essa linha
regiao   = resumo_por_regiao(rows)
top      = top_vendedor(vendedor)

# imprime
print("=== RELATÓRIO DE VENDAS ===")
print(f"\n{top}")

print("\n--- Por vendedor ---")
for nome, dados in vendedor.items():
    print(f"{nome:<15} | {dados['quantidade']} vendas | R$ {dados['valor']:.2f}")

print("\n--- Por região ---")
for reg, dados in regiao.items():
    print(f"{reg:<10} | {dados['quantidade']} vendas | R$ {dados['valor']:.2f}")

# salva CSV
with open("relatorio.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["vendedor", "quantidade", "valor"])
    writer.writeheader()
    for nome, dados in vendedor.items():
        writer.writerow({
            "vendedor":   nome,
            "quantidade": dados["quantidade"],
            "valor":      dados["valor"]
        })

print("\nRelatório salvo em relatorio.csv")