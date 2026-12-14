import os
import re
import pandas as pd
from google_play_scraper import Sort, reviews


SAIDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "saidas_coleta")
os.makedirs(SAIDA, exist_ok=True)


# 1. CONFIGURAÇÕES DA COLETA ==============================================================================

APP_ID = "com.duolingo"
IDIOMA = "pt"
PAIS = "br"
QUANTIDADE_COLETA = 6000  # Ajuste conforme necessário (ex: 2000 a 5000)
MIN_PALAVRAS = 15         # Descarta comentários muito curtos (ex: "muito bom")

# Dicionário de palavras-chave por dimensão do estudo 
PALAVRAS_CHAVE = {
    "Temporal_Retencao": [
        "ofensiva", "streak", "vício", "viciado", "viciante",
        "notificação", "notificações", "lembrete", "toda hora",
        "meta diária", "todo dia", "todos os dias", "diariamente",
        "perder o dia", "congelar", "bloqueio de ofensiva", "gelo",
        "tempo demais", "horas no app", "xp", "dobro de xp",
        "farmar", "dourado", "repetitivo", "madrugador", "corujão"
    ],
    "Monetario_Obstrucao": [
        "energia", "barra de energia", "bateria", "coração", "corações",
        "vidas", "sem vida", "perder vida", "anúncio", "anúncios",
        "propaganda", "propagandas", "comercial", "assistir vídeo",
        "pagar", "assinatura", "assinar", "cancelar", "cancelamento",
        "cobrança", "cobrou", "renovação", "teste grátis", "duolingo super",
        "duolingo plus", "duolingo max", "gema", "gemas", "cristal",
        "cristais", "caro", "dinheiro", "premium", "microtransação",
        "paywall", "mercenário"
    ],
    "Social_Colaborativo": [
        "liga", "ligas", "ranking", "rankings", "pódio", "rebaixado",
        "zona de rebaixamento", "amigo", "amigos", "amizade",
        "missão", "missões", "missão de amigos", "competir", "competição",
        "competitivo", "torneio", "desafio", "desafios",
        "ofensiva compartilhada", "ofensiva de amigos", "cutucar",
        "seguir", "seguidores"
    ],
    "Psicologico_Personificacao": [
        "coruja", "corujinha", "o duo", "duo", "mascote", "personagem",
        "personagens", "widget", "ícone", "culpa", "culpado", "ansiedade",
        "ansioso", "pressão", "estresse", "estressante", "triste",
        "chorando", "bravo", "ameaça", "chantagem", "chantagem emocional",
        "manipulação", "manipulador", "manipulativo", "obrigação",
        "me obriga", "obrigam", "forçando", "medo de perder",
        "perder a ofensiva", "frustração", "frustrante", "desinstalei"
    ],
    "Algoritmico_IA_Vigilancia": [
        "inteligência artificial", "ia", "duolingo max", "videochamada",
        "chamada de vídeo", "lily", "robô", "voz robótica",
        "explicar minha resposta", "algoritmo", "privacidade", "dados",
        "microfone", "gravar voz", "rastreamento", "permissão",
        "permissões", "fluência", "aprender de verdade", "não ensina",
        "não aprendo", "superficial", "ilusão"
    ]
}

# Pré-compila os padrões regex uma única vez 
PADROES_COMPILADOS = {
    dimensao: [
        (termo.strip(), re.compile(rf"\b{re.escape(termo.strip())}\b"))
        for termo in termos
    ]
    for dimensao, termos in PALAVRAS_CHAVE.items()
}


# 2. COLETA NA GOOGLE PLAY STORE ==============================================================================

print(f"Iniciando coleta de {QUANTIDADE_COLETA} avaliações de '{APP_ID}' ({IDIOMA}/{PAIS})...")

resultado, _ = reviews(
    APP_ID,
    lang=IDIOMA,
    country=PAIS,
    sort=Sort.NEWEST,  # Mais recentes (captura mudanças recentes como energia/IA)
    count=QUANTIDADE_COLETA
)

df_bruto = pd.DataFrame(resultado)
print(f"Total coletado: {len(df_bruto)} avaliações.")


# 3. ANONIMIZAÇÃO IMEDIATA (CUIDADOS ÉTICOS / LGPD) ==============================================================================
# Descarta userName, userImage e dados de resposta do desenvolvedor
colunas_anonimas = [
    "reviewId",
    "content",
    "score",
    "thumbsUpCount",
    "reviewCreatedVersion",
    "at"
]
df = df_bruto[colunas_anonimas].copy()
df = df.dropna(subset=["content"])

# Cria um ID sequencial anônimo para citar no artigo (ex: R0001, R0002...)
df.insert(0, "id_anonimo", [f"R{i:04d}" for i in range(1, len(df) + 1)])

# Remove o reviewId original antes de exportar para Ciência Aberta
df_export_completo = df.drop(columns=["reviewId"])
df_export_completo.to_csv(
    os.path.join(SAIDA, "corpus_completo_anonimizado.csv"),
    index=False,
    encoding="utf-8-sig"
)


# 4. FILTRAGEM POR TAMANHO E PALAVRAS-CHAVE ==============================================================================

df["num_palavras"] = df["content"].apply(lambda x: len(str(x).split()))
df_tamanho = df[df["num_palavras"] >= MIN_PALAVRAS].copy()

def classificar_dimensoes(texto):
    texto_norm = str(texto).lower()
    dimensoes_encontradas = []
    termos_encontrados = []

    for dimensao, padroes in PADROES_COMPILADOS.items():
        matches = [termo for termo, regex in padroes if regex.search(texto_norm)]
        if matches:
            dimensoes_encontradas.append(dimensao)
            termos_encontrados.extend(matches)

    return pd.Series([
        ", ".join(dimensoes_encontradas),
        ", ".join(sorted(set(termos_encontrados))),
        len(dimensoes_encontradas)
    ])

df_tamanho[["dimensoes_detectadas", "termos_encontrados", "qtd_dimensoes"]] = (
    df_tamanho["content"].apply(classificar_dimensoes)
)

# Mantém apenas avaliações que mencionam ao menos 1 dimensão de interesse
df_filtrado = df_tamanho[df_tamanho["qtd_dimensoes"] > 0].copy()

# Adiciona colunas vazias prontas para a dupla codificação no Google Sheets
df_filtrado["codificador_1"] = ""
df_filtrado["codificador_2"] = ""
df_filtrado["consenso_final"] = ""
df_filtrado["observacoes"] = ""

# Ordena priorizando avaliações com mais dimensões e mais votos "útil"
df_filtrado = df_filtrado.sort_values(
    by=["qtd_dimensoes", "thumbsUpCount"],
    ascending=[False, False]
).drop(columns=["reviewId"])

df_filtrado.to_csv(
    os.path.join(SAIDA, "corpus_filtrado.csv"),
    index=False,
    encoding="utf-8-sig"
)


# 5. RELATÓRIO DE METODOLOGIA (NÚMEROS PARA O ARTIGO)
# 5. RELATÓRIO DE METODOLOGIA (NÚMEROS PARA O ARTIGO) 
print("\n" + "=" * 60)
print("RESUMO DA COLETA E FILTRAGEM (USE NA SEÇÃO DE METODOLOGIA)")
print("=" * 60)
print(f"1. Total coletado inicialmente:        {len(df)}")
print(f"2. Após filtro (>= {MIN_PALAVRAS} palavras):      {len(df_tamanho)}")
print(f"3. Após filtro de palavras-chave:      {len(df_filtrado)}")
print("\nDistribuição por nota (estrelas) na amostra filtrada:")
print(df_filtrado["score"].value_counts().sort_index())

print("\nMenções por dimensão na amostra filtrada:")
for dim in PALAVRAS_CHAVE.keys():
    qtd = df_filtrado["dimensoes_detectadas"].str.contains(dim).sum()
    print(f"  - {dim}: {qtd}")

print("\nArquivos gerados com sucesso:")
print("  1) coleta/saidas_coleta/corpus_completo_anonimizado.csv")
print("  2) coleta/saidas_coleta/corpus_filtrado.csv")