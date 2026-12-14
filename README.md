# Padrões enganosos no Duolingo: artefatos do estudo

Material suplementar do artigo submetido ao SBSC 2027. Ele reúne o script de coleta, o corpus
anonimizado, o codebook e os cálculos de concordância entre codificadores.

## Estrutura

```
dados/
  corpus_completo_anonimizado.csv  6.000 avaliações coletadas da Google Play (pt-BR), sem identificação
  corpus_filtrado.csv              456 avaliações com >= 15 palavras e ao menos 1 palavra-chave (antes da codificação)
  corpus_codificado.csv            as mesmas 456 avaliações codificadas (coluna Consenso_final)
  dupla_codificacao.csv            91 avaliações (20%) codificadas por dois codificadores
coleta/
  coleta_duolingo.py               coleta, anonimização e filtragem por palavras-chave
  preparar_codificacao_456.py      divisão estratificada por nota: 20% dupla codificação, seed 42
codebook/
  codebook.md                      definição de cada código e de cada espectro
concordancia/
  calcular_kappa.py                Kappa de Cohen (por código e por espectro), Jaccard e concordância
  resultados_kappa.md              tabela de resultados da validação
```

## Dicionário de dados

| Coluna | Descrição |
|---|---|
| `id_anonimo` | ID sequencial criao na coleta (R0001…). Não corresponde a nenhum identificador da loja. |
| `content` | Texto da avaliação |
| `score` | Nota em estrelas (1–5) |
| `thumbsUpCount` | Votos "útil" |
| `reviewCreatedVersion` | Versão do app no momento da avaliação |
| `at` | Data e hora da avaliação |
| `num_palavras` | Número de palavras do texto |
| `dimensoes_detectadas`, `termos_encontrados`, `qtd_dimensoes` | Resultado do filtro de palavras-chave |
| `Codificador_1`, `Codificador_2` | Códigos atribuídos por cada codificador. `Codificador_2` só é preenchido nas 91 avaliações da amostra de validação. Fora dessa amostra, os códigos estão em `Consenso_final`. |
| `Consenso_final` | Códigos finais após consenso (ver `codebook/codebook.md`) |
| `observacoes` | Notas dos codificadores |
| `dupla_codificacao` | `SIM` = faz parte da amostra de validação (n = 91) |

**Observação:** as métricas de concordância usam apenas `dupla_codificacao.csv`, isto é, as 91
avaliações da amostra estratificada de 20% (`dupla_codificacao = SIM`).

## Como reproduzir

Requer Python 3.10+.

```bash
pip install -r requirements.txt

python concordancia/calcular_kappa.py       # métricas de concordância
python coleta/preparar_codificacao_456.py   # refaz a divisão 20/80 -> coleta/saidas_divisao/
```

Os scripts podem ser executados a partir de qualquer pasta.

`coleta/coleta_duolingo.py` faz uma **nova** coleta na Google Play. Como as avaliações mudam com
o tempo, o resultado não será idêntico ao corpus do estudo. Por isso, ele grava em

`coleta/saidas_coleta/` e não sobrescreve `dados/`.

## Cuidados éticos

- Os dados são avaliações públicas da Google Play Store.
- Nome de usuário, foto e ID original da avaliação foram descatados no próprio script de
  coleta, antes de qualquer gravação em disco.
- No artigo, as citações de avaliações foram parafrseadas ou encurtadas para dificultar a
  busca reversa.
- Os dados devem ser usados apenas para pesquisa. Não tente reidentificar os autores das
  avaliações.

## Aprendizagens

- Uma ótima oportunidade de adaptação do estudo que já vinha realizando. 