# Codebook

Livro de códigos usado na codificação qualitativa das 456 avaliações do corpus
(`dados/corpus_codificado.csv`, coluna `Consenso_final`).

## Regras gerais

- **Unidade de análise:** a avaliação inteira.
- **Codificação múltipla:** uma avaliação pode receber vários códigos, separados por vírgula.
- **Formato do código:** `ESPECTRO_PADRAO`. O prefixo antes de `_` é o espectro, que é usado no Kappa por espectro.
- **`NAO_APLICA`** é exclusivo: não se combina com outros códigos.
- **Dupla codificação:** 91 avaliações (20% de N = 456, estratificadas por nota, seed 42) foram codificadas de forma independente por dois codificadores. As divergências foram resolvidas em reunião de consenso (ver `concordancia/`).

## Camadas

1. **Dedutiva:** cinco espectros de padrões enganosos, com base em Gray et al. (2024), Nie et al. (2024), Zagal et al. (2013), Baroni e Pereira (2024) e Shi et al. (2026).
2. **Contraponto:** benefício percebido (*Bright Patterns*, Sandhaus, 2023).
3. **Indutiva (codificação aberta):** fenômenos emergentes dos relatos brasileiros.

## Códigos

### 1. Temporal e retenção

| Código | Padrão / conceito | Critério de inclusão (quando marcar) | Base teórica |
|---|---|---|---|
| `TEMP_URG` | *Fake Urgency* / *Fake Scarcity* | Relatos sobre pressão de tempo artificial, prazos curtos para ofertas, bônus de XP com cronômetro ou eventos temporários que apressam o uso. | Gray et al. (2024); Nie et al. (2024) |
| `TEMP_APPT` | *Playing by Appointment* | Sensação de obrigação de entrar no app todos os dias ou em horários fixos (ex.: manter a ofensiva/*streak*, baús Madrugador/Corujão) para não perder progresso. | Nie et al. (2024); Zagal et al. (2013) |
| `TEMP_GRIND` | *Grinding* / *Attention Capture* | Relatos de uso excessivo, vício, repetição mecânica de lições só para farmar XP e itens, deixar unidades douradas ou permanecer no app mais tempo que o planejado. | Gray et al. (2024); Nie et al. (2024) |

### 2. Monetário e obstrução

| Código | Padrão / conceito | Critério de inclusão (quando marcar) | Base teórica |
|---|---|---|---|
| `MON_OBST` | *Pay to Avoid* / *Pay-to-Play* (vidas e energia) | Frustração com limites artificiais de uso (sistema de energia, barra de bateria ou perda de corações/vidas) que interrompem o estudo e empurram para planos pagos (Super/Max). | Nie et al. (2024); Gray et al. (2024) |
| `MON_ADS` | *Forced Ads* / *Watch Ads to Unlock* | Reclamações sobre excesso de anúncios, propagandas intrusivas ou obrigatoriedade de assistir a vídeos para recuperar vidas/energia ou avançar. | Nie et al. (2024) |
| `MON_MOEDA` | *Intermediate Currency* / *Hidden Costs* | Críticas ao uso de gemas/cristais para mascarar custos reais (ex.: comprar congelamento de ofensiva ou manter liga) ou a custos ocultos; também recursos insuficientes do app. | Gray et al. (2024); Nie et al. (2024) |
| `MON_ROACH` | *Roach Motel* / *Forced Continuity* | Dificuldade para cancelar a assinatura, cobrança inesperada após o teste grátis ou renovação automática sem aviso claro. | Gray et al. (2024); Baroni e Pereira (2024) |

### 3. Social e colaborativo

| Código | Padrão / conceito | Critério de inclusão (quando marcar) | Base teórica |
|---|---|---|---|
| `SOC_COMP` | *Fake Social Proof* / competição tóxica | Pressão ou reação gerada por ligas, rankings, medo de rebaixamento ou comparação social que desvia o foco do aprendizado para a disputa de pontos. | Gray et al. (2024); Baroni e Pereira (2024) |
| `SOC_COLAB` | *Social Pyramid* / pressão entre pares | Cobrança ou constrangimento envolvendo amigos (ex.: *Friends Quests*, ofensivas compartilhadas, cutucadas ou convites para recrutar contatos). | Gray et al. (2024); Nie et al. (2024) |
| `SOC_NAG` | *Nagging* | Reclamações sobre notificações insistentes, repetitivas ou intrusivas que tentam forçar o retorno ao aplicativo. | Gray et al. (2024); Nie et al. (2024) |

### 4. Psicológico e personificação

| Código | Padrão / conceito | Critério de inclusão (quando marcar) | Base teórica |
|---|---|---|---|
| `PSI_CUTE` | *Cuteness* / *Confirmshaming* | Reações emocionais, inclusive positivas, ao mascote Duo ou a personagens (coruja triste/brava, *widgets* apelativos, tom de culpa, chantagem emocional ou "ameaças" irônicas). | Gray et al. (2024); Stockman e Nottingham (2024) |
| `PSI_FOMO` | *Fear of Missing Out* (FoMO) / aversão à perda / *Invested Value* | Ansiedade, estresse, tristeza ou raiva ligados ao medo de perder a ofensiva, medalhas mensais, conquistas ou itens limitados distribuídos de forma semelhante a prêmios (incluindo desinstalar o app após perder a sequência). | Nie et al. (2024) |
| `PSI_UI` | *Interface Interference* / *Bad Defaults* | Confusão com a interface, botões enganosos, destaque visual excessivo para o plano pago (*False Hierarchy*) ou configurações padrão invasivas. | Gray et al. (2024); Nie et al. (2024) |

### 5. Algorítmico, IA e vigilância

| Código | Padrão / conceito | Critério de inclusão (quando marcar) | Base teórica |
|---|---|---|---|
| `IA_QUAL` | *Opaque Reasoning* / ilusão de fluência | Críticas a recursos de IA (ex.: Duolingo Max, Lily, vozes robóticas), falta de explicação real dos erros ou percepção de que o app gera sensação de progresso sem ensinar de verdade. | Shi et al. (2026); Liao et al. (2020) |
| `IA_VIG` | *Surveillance Capitalism* / privacidade | Preocupações com coleta excessiva de dados, privacidade da conta, rastreamento, permissões de microfone/voz, personalização invasiva ou uso de dados sem consentimento claro. | Baroni e Pereira (2024); Shi et al. (2026) |

### Benefício percebido

| Código | Padrão / conceito | Critério de inclusão (quando marcar) | Base teórica |
|---|---|---|---|
| `BEN_MOT` | Engajamento positivo e motivacional | O usuário elogia explicitamente mecânicas (ofensiva, ligas, mascote, revisões) como positivas para sua disciplina, motivação ou aprendizagem, sem relatar pressão negativa, ou recomenda o app relatando boa experiência. | Sandhaus (2023) |

### Indutivo (codificação aberta)

| Código | Padrão / conceito | Critério de inclusão (quando marcar) | Base teórica |
|---|---|---|---|
| `EMERG_OUTRO` | Fenômeno emergente | Qualquer padrão relevante que não se encaixe nos códigos acima. Sempre detalhar na coluna `observacoes` para discussão na reunião de consenso. | Análise indutiva |

### Descarte

| Código | Padrão / conceito | Critério de inclusão (quando marcar) | Base teórica |
|---|---|---|---|
| `NAO_APLICA` | Falso positivo / irrelevante | O comentário passou pelo filtro de palavras-chave, mas não trata de design, gamificação, monetização ou IA (ex.: *bug* técnico isolado ou erro de tradução pontual). | Critério de exclusão |

## Frequência no corpus final (N = 456)

| Código | n | Código | n |
|---|---|---|---|
| BEN_MOT | 238 | PSI_UI | 24 |
| MON_OBST | 121 | IA_QUAL | 15 |
| MON_ADS | 71 | MON_MOEDA | 15 |
| PSI_CUTE | 66 | EMERG_OUTRO | 12 |
| TEMP_APPT | 41 | MON_ROACH | 9 |
| PSI_FOMO | 34 | SOC_COMP | 9 |
| TEMP_GRIND | 28 | SOC_NAG | 7 |
| NAO_APLICA | 27 | SOC_COLAB | 4 |
| TEMP_URG | 26 | IA_VIG | 2 |
