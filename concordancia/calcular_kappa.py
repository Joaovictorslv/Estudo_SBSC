import csv
import os


# 1. FUNÇÕES AUXILIARES ===================================================================


def extrair_codigos(celula):
    if not celula:
        return set()
    return {
        c.strip().upper()
        for c in str(celula).replace(";", ",").split(",")
        if c.strip()
    }

def calcular_kappa_binario(y1, y2):
    n = len(y1)
    if n == 0:
        return 0.0
    po = sum(1 for a, b in zip(y1, y2) if a == b) / n
    p1_sim = sum(y1) / n
    p2_sim = sum(y2) / n
    pe = (p1_sim * p2_sim) + ((1 - p1_sim) * (1 - p2_sim))
    if pe == 1.0:
        return 1.0 if po == 1.0 else 0.0
    return (po - pe) / (1.0 - pe)


# 2. LEITURA DO CSV ======================================================================


RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARQUIVO = os.path.join(RAIZ, "dados", "dupla_codificacao.csv")

c1, c2 = [], []
with open(ARQUIVO, mode="r", encoding="utf-8-sig", newline="") as f:
    leitor = csv.DictReader(f)
    for linha in leitor:
        v1 = (linha.get("Codificador_1") or "").strip()
        v2 = (linha.get("Codificador_2") or "").strip()
        if v1 and v2:
            c1.append(extrair_codigos(v1))
            c2.append(extrair_codigos(v2))


# 3. MÉTRICAS POR ITEM (AVALIAÇÃO ) ======================================================

n_itens = len(c1)
exatos = sum(1 for a, b in zip(c1, c2) if a == b)
parciais = sum(1 for a, b in zip(c1, c2) if len(a & b) > 0)
jaccard = sum(
    len(a & b) / len(a | b) if len(a | b) > 0 else 1.0
    for a, b in zip(c1, c2)
) / n_itens


# 4. KAPPA DE COHEN AGRUPADO (POOLED / MICRO) POR CÓDIGO

todos_codigos = sorted(set().union(*c1).union(*c2))
y1_geral, y2_geral = [], []

print("=== KAPPA POR CÓDIGO ===")
for cod in todos_codigos:
    v1 = [1 if cod in s else 0 for s in c1]
    v2 = [1 if cod in s else 0 for s in c2]
    y1_geral.extend(v1)
    y2_geral.extend(v2)
    k = calcular_kappa_binario(v1, v2)
    ambos = sum(1 for a, b in zip(v1, v2) if a == 1 and b == 1)
    print(f"{cod:14s} | C1={sum(v1):2d} | C2={sum(v2):2d} | Ambos={ambos:2d} | Kappa={k:.4f}")

kappa_micro = calcular_kappa_binario(y1_geral, y2_geral)
concordancia_binaria = (sum(1 for a, b in zip(y1_geral, y2_geral) if a == b) / len(y1_geral)) * 100


# 5. KAPPA DE COHEN AGRUPADO POR ESPECTRO ================================================

s1 = [{x.split("_")[0] for x in s} for s in c1]
s2 = [{x.split("_")[0] for x in s} for s in c2]
todos_espectros = sorted(set().union(*s1).union(*s2))
y1_esp, y2_esp = [], []

print("\n=== KAPPA POR ESPECTRO ===")
for esp in todos_espectros:
    v1 = [1 if esp in s else 0 for s in s1]
    v2 = [1 if esp in s else 0 for s in s2]
    y1_esp.extend(v1)
    y2_esp.extend(v2)
    k = calcular_kappa_binario(v1, v2)
    ambos = sum(1 for a, b in zip(v1, v2) if a == 1 and b == 1)
    print(f"{esp:12s} | C1={sum(v1):2d} | C2={sum(v2):2d} | Ambos={ambos:2d} | Kappa={k:.4f}")

kappa_espectro = calcular_kappa_binario(y1_esp, y2_esp)
concordancia_espectro = (sum(1 for a, b in zip(y1_esp, y2_esp) if a == b) / len(y1_esp)) * 100


# 6. RESUMO FINAL =========================================================================

print("\n" + "=" * 60)
print("RESUMO DA VALIDAÇÃO ENTRE CODIFICADORES (20% DE N = 456)")
print("=" * 60)
print(f"Avaliações analisadas (n):           {n_itens}")
print(f"Códigos únicos observados:           {len(todos_codigos)}")
print(f"Total de decisões binárias:          {len(y1_geral)}")
print(f"Concordância exata:                  {exatos}/{n_itens} ({exatos/n_itens*100:.1f}%)")
print(f"Concordância parcial ou exata:       {parciais}/{n_itens} ({parciais/n_itens*100:.1f}%)")
print(f"Índice de Jaccard médio:             {jaccard:.4f}")
print(f"Kappa Agrupado (por código):         {kappa_micro:.4f} (Concordância: {concordancia_binaria:.2f}%)")
print(f"Kappa Agrupado (por espectro):       {kappa_espectro:.4f} (Concordância: {concordancia_espectro:.2f}%)")