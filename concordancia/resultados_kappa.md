# **Resumo da Validação**

Amostragem: **20% de N \= 456**

| Métrica | Valor | Detalhes |
| :---- | :---- | :---- |
| **Avaliações Analisadas (\$n\$)** | 91 | Amostra validada |
| **Códigos Únicos Observados** | 17 | Total no conjunto |
| **Decisões Binárias Totais** | 1.547 | Avaliações individuais |
| **Concordância Exata** | 62.6% | 57 de 91 avaliações |
| **Concordância Parcial ou Exata** | 96.7% | 88 de 91 avaliações |
| **Índice de Jaccard Médio** | 0.7912 | Medida de similaridade |
| **Kappa Agrupado (por Código)** | 0.8007 | Concordância geral: 96,51% |
| **Kappa Agrupado (por Espectro)** | 0.8281 | Concordância geral: 94,64% |

# **Kappa por Código**

| Código | Codificador 1 (C1) | Codificador 2 (C2) | Ambos | Índice Kappa |
| :---- | :---- | :---- | :---- | :---- |
| `BEN_MOT` | 45 | 53 | 45 | 0.8245 |
| `EMERG_OUTRO` | 3 | 6 | 2 | 0.4189 |
| `IA_QUAL` | 5 | 3 | 2 | 0.4785 |
| `MON_ADS` | 18 | 16 | 16 | 0.9277 |
| `MON_MOEDA` | 4 | 6 | 4 | 0.7889 |
| `MON_OBST` | 23 | 23 | 21 | 0.8836 |
| `MON_ROACH` | 1 | 1 | 1 | 1.0000 |
| `NAO_APLICA` | 6 | 6 | 6 | 1.0000 |
| `PSI_CUTE` | 17 | 12 | 11 | 0.7145 |
| `PSI_FOMO` | 4 | 2 | 2 | 0.6566 |
| `PSI_UI` | 5 | 10 | 4 | 0.4964 |
| `SOC_COLAB` | 0 | 1 | 0 | 0.0000 |
| `SOC_COMP` | 3 | 3 | 3 | 1.0000 |
| `SOC_NAG` | 1 | 1 | 1 | 1.0000 |
| `TEMP_APPT` | 3 | 7 | 3 | 0.5806 |
| `TEMP_GRIND` | 3 | 3 | 1 | 0.3106 |
| `TEMP_URG` | 4 | 2 | 1 | 0.3132 |

##   **Kappa por Espectro**

| Espectro | Codificador 1 (C1) | Codificador 2 (C2) | Ambos | Índice Kappa |
| :---- | :---- | :---- | :---- | :---- |
| `BEN` | 45 | 53 | 45 | 0.8245 |
| `EMERG` | 3 | 6 | 2 | 0.4189 |
| `IA` | 5 | 3 | 2 | 0.4785 |
| `MON` | 41 | 40 | 40 | 0.9778 |
| `NAO` | 6 | 6 | 6 | 1.0000 |
| `PSI` | 24 | 24 | 17 | 0.6039 |
| `SOC` | 4 | 5 | 4 | 0.8832 |
| `TEMP` | 6 | 10 | 5 | 0.5913 |


# **Nota sobre a amostra de dupla codificação**

* A amostra de validação tem **91 avaliações** (20% de N = 456, estratificada por nota: 1★ 14, 2★ 6, 3★ 9, 4★ 20, 5★ 42; seed 42), marcadas `dupla_codificacao = SIM`.
* As avaliações restantes foram codificadas pelo Codificador 1.
