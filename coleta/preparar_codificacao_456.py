import os

import pandas as pd

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAIDA = os.path.join(RAIZ, "coleta", "saidas_divisao")
os.makedirs(SAIDA, exist_ok=True)

# ==============================================================================
# 1. CONFIGURAÇÕES DA DIVISÃO ESTRATIFICADA (REPRODUTÍVEL)
# ==============================================================================
ARQUIVO_ENTRADA = os.path.join(RAIZ, "dados", "corpus_filtrado.csv")
SEED = 42
PROPORCAO_DUPLA = 0.20  # 20% do corpus para validação entre codificadores

# ==============================================================================
# 2. CARREGAMENTO E SEPARAÇÃO ESTRATIFICADA POR NOTA (1 A 5 ESTRELAS)
# ==============================================================================
df = pd.read_csv(ARQUIVO_ENTRADA, encoding="utf-8-sig")

partes_dupla = []
partes_c1 = []

for nota, grupo in df.groupby("score"):
    # Embaralha o estrato de forma reprodutível
    grupo_emb = grupo.sample(frac=1, random_state=SEED).reset_index(drop=True)
    
    # Separa 20% do estrato para dupla codificação (Codificador 1 + Codificador 2)
    n_dupla = max(1, round(len(grupo_emb) * PROPORCAO_DUPLA))
    
    bloco_dupla = grupo_emb.iloc[:n_dupla].copy()
    bloco_dupla["dupla_codificacao"] = "SIM"
    bloco_dupla["responsavel"] = "AMBOS"
    
    # Os 80% restantes ficam integralmente com o Codificador 1
    bloco_c1 = grupo_emb.iloc[n_dupla:].copy()
    bloco_c1["dupla_codificacao"] = "NAO"
    bloco_c1["responsavel"] = "CODIFICADOR_1"
    
    partes_dupla.append(bloco_dupla)
    partes_c1.append(bloco_c1)

# Consolida e embaralha a ordem final para evitar viés de leitura por nota
df_dupla = pd.concat(partes_dupla, ignore_index=True).sample(frac=1, random_state=SEED).reset_index(drop=True)
df_c1 = pd.concat(partes_c1, ignore_index=True).sample(frac=1, random_state=SEED).reset_index(drop=True)
df_mestre = pd.concat([df_dupla, df_c1], ignore_index=True).sample(frac=1, random_state=SEED).reset_index(drop=True)

# ==============================================================================
# 3. EXPORTAÇÃO DOS ARQUIVOS
# ==============================================================================
df_mestre.to_csv(os.path.join(SAIDA, "corpus_456_mestre_codificacao.csv"), index=False, encoding="utf-8-sig")
df_dupla.to_csv(os.path.join(SAIDA, "dupla_codificacao_20pct.csv"), index=False, encoding="utf-8-sig")
df_c1.to_csv(os.path.join(SAIDA, "codificador_1_restante_80pct.csv"), index=False, encoding="utf-8-sig")

# ==============================================================================
# 4. RESUMO PARA A SEÇÃO DE METODOLOGIA
# ==============================================================================
print("=" * 60)
print("DIVISÃO DO CORPUS (N = 456) CONCLUÍDA COM SUCESSO")
print("=" * 60)
print(f"Total do corpus:                      {len(df_mestre)}")
print(f"Dupla codificação (20% - AMBOS):      {len(df_dupla)}")
print(f"Restante (80% - CODIFICADOR_1):       {len(df_c1)}")

print("\nDistribuição por nota na Dupla Codificação (20%):")
print(df_dupla["score"].value_counts().sort_index())

print("\nArquivos gerados:")
print("  1) corpus_456_mestre_codificacao.csv")
print("  2) dupla_codificacao_20pct.csv")
print("  3) codificador_1_restante_80pct.csv")