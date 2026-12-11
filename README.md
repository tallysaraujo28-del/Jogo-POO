# Arquivo: 666

## 1. Visão Geral

**Arquivo: 666** é um jogo de investigação e ação em mundo aberto, ambientado na cidade de **Cine City**. O protagonista, **John Souza**, é um investigador criminal da Polícia Federal que acaba descobrindo que a cidade abriga vários assassinos em série e outras ameaças inspiradas em figuras famosas do cinema e de outras obras de ficção.

- **Gênero:** Investigação / Ação / Mundo aberto
- **Plataforma:** PC (Windows)
- **Tecnologia:** Python + Pygame

---

## 2. Objetivo do Jogo

O jogador precisa desvendar uma série de casos, cada um representado por uma fase com um antagonista principal.

- Cada caso deve ser investigado por meio da coleta de pistas, interrogatórios, exploração da cidade e resolução de enigmas.
- As missões podem envolver combate, perseguições, furtividade, sobrevivência, manipulação e escolhas de diálogo.
- Os casos principais terminam quando o antagonista é derrotado, preso ou neutralizado, conforme as possibilidades da missão.
- As missões secundárias apresentam ameaças independentes, recompensas e histórias adicionais.
- Um caso secreto oferece um desafio excepcionalmente difícil.
- O confronto final envolve Jigsaw e conecta os acontecimentos dos casos anteriores.
- O jogo é vencido ao concluir todos os casos principais.

---

## 3. Personagem Principal

**John Souza** é um investigador criminal da Polícia Federal com quatro anos de serviço. Apesar da experiência, é um pouco incompetente, o que dá um tom de humor e humanidade ao personagem.

**Movimentação:** anda devagar, mas pode correr.

### Status

| Status | Descrição |
|---|---|
| Pontos de Vida (PV) | Saúde do personagem |
| Pontos de Esforço (PE) | Usados em ações especiais, como correr e utilizar habilidades |
| Pontos de Experiência (EXP) | Utilizados na progressão do personagem |
| Dinheiro | Utilizado para comprar itens e equipamentos |

### Atributos principais

| Atributo | Função |
|---|---|
| Força | Dano em combate corpo a corpo |
| Agilidade | Velocidade, movimentação e esquiva |
| Inteligência | Investigação, puzzles e análise de pistas |
| Vigor | Vida e resistência |
| Carisma | Interações com NPCs, interrogatórios e negociação de preços |

Os atributos podem influenciar os diálogos, as opções de investigação e a resolução de determinadas situações. Uma abordagem inadequada pode dificultar um caso, enquanto uma escolha inteligente pode evitar um confronto desnecessário.

---

## 4. Inimigos e Obstáculos

Os antagonistas incluem chefes principais, subchefes, capangas e inimigos comuns. Cada categoria apresenta desafios diferentes.

### 4.1. Tipos de comportamento

- **Diretos:** partem para o confronto aberto.
- **Táticos e furtivos:** utilizam armadilhas, emboscadas e manipulação.
- **Investigativos:** exigem a descoberta de pistas e a análise de contradições.
- **Sobrenaturais:** apresentam habilidades fora do comum.
- **Experimentais:** são criaturas resultantes de experiências científicas ou transformações.
- **Perseguidores:** pressionam o jogador durante fugas e sequências de sobrevivência.

Ao ser atingido por um inimigo, o jogador pode perder pontos de vida ou sofrer efeitos negativos. Se os PV chegarem a zero, ocorre a derrota.

### 4.2. Chefes principais

Os chefes principais constituem a progressão central da história. Cada um possui uma identidade de gameplay própria.

#### Chefe 1 — Michael Myers

**Estilo:** terror, sobrevivência e exploração.

Michael Myers é uma ameaça persistente que pressiona John durante a investigação. O jogador precisa explorar áreas da cidade, encontrar recursos e preparar-se para o confronto.

- Exploração de ambientes perigosos.
- Coleta de itens e recursos.
- Fugas e momentos de perseguição.
- Combate contra uma ameaça difícil de deter.

O objetivo é transmitir a sensação de estar sendo perseguido por alguém que não desiste facilmente.

#### Chefe 2 — Ghostface

**Estilo:** investigação criminal, interrogatórios e combate.

O caso de Ghostface é centrado na investigação de assassinatos e na descoberta da identidade dos responsáveis. A ameaça pode envolver mais de uma pessoa utilizando a identidade de Ghostface.

- Coleta e comparação de provas.
- Interrogatórios de suspeitos.
- Identificação de contradições.
- Combate corpo a corpo e perseguições.
- Decisões que podem facilitar ou dificultar a investigação.

O jogador precisa utilizar os atributos de John para descobrir quem está por trás dos crimes.

#### Chefe 3 — Krampus

**Estilo:** combate contra grupos de inimigos e sobrevivência.

Krampus representa uma ameaça acompanhada por criaturas e capangas. A missão concentra-se na sobrevivência diante de vários inimigos, na exploração de uma área perigosa e na preparação para o confronto principal.

- Combate contra grupos de criaturas.
- Administração de recursos e itens.
- Exploração de áreas hostis.
- Enfrentamento de inimigos com comportamentos variados.

A ambientação pode explorar o imaginário natalino sombrio associado ao personagem, sem exigir que todos os casos aconteçam durante a mesma época do ano.

#### Chefe 4 — Predator

**Estilo:** caça, furtividade e combate tático.

Predator é um caçador tecnologicamente avançado que transforma John em sua presa. Diferentemente de Michael Myers, sua ameaça está na capacidade de rastrear, observar e atacar de maneira estratégica.

- Encontrar sinais da presença do caçador.
- Utilizar o ambiente para evitar ser detectado.
- Preparar equipamentos e estratégias.
- Sobreviver a ataques de um inimigo tecnologicamente superior.
- Identificar oportunidades para contra-atacar.

O jogador precisa observar o comportamento do inimigo e escolher cuidadosamente quando lutar ou fugir.

#### Chefe 5 — Jigsaw

**Estilo:** puzzles, investigação e suspense psicológico.

Jigsaw é o antagonista do confronto final. Sua missão coloca à prova a capacidade de John de analisar pistas, resolver enigmas e tomar decisões sob pressão.

- Puzzles e armadilhas.
- Exploração de ambientes fechados.
- Decisões com consequências.
- Investigação das conexões entre os casos anteriores.
- Revelações sobre a trama central.

O confronto final reúne elementos dos desafios anteriores e revela a ligação de Jigsaw com os acontecimentos da cidade. A forma exata como os outros antagonistas se relacionam com seu plano será definida durante o desenvolvimento da história.

### 4.3. Subchefes de missões secundárias

Os subchefes são antagonistas de missões opcionais. Cada um possui uma mecânica própria e amplia a variedade de desafios do jogo.

#### Subchefe 1 — Christine

**Origem:** *Christine*.

**Estilo:** perseguição e sabotagem.

Christine é um carro assassino que ameaça John durante uma missão secundária.

- Perseguições pelas ruas de Cine City.
- Utilização do cenário para escapar.
- Descoberta de maneiras de impedir os ataques do veículo.
- Possibilidade de sabotagem para neutralizar a ameaça.

A missão deve aproveitar os sistemas existentes de movimentação e combate, evitando a necessidade de criar um sistema completo de direção caso isso aumente demais o escopo do projeto.

#### Subchefe 2 — Chucky

**Origem:** *Brinquedo Assassino* (*Child's Play*).

**Estilo:** emboscadas, armadilhas e suspense.

Chucky é um inimigo pequeno, traiçoeiro e imprevisível, capaz de surpreender John quando ele menos espera.

- Emboscadas em ambientes fechados.
- Armadilhas e objetos utilizados contra o jogador.
- Busca por pistas sobre os ataques.
- Combate adaptado ao tamanho e ao comportamento do personagem.
- Possibilidade de situações de humor sombrio.

A missão deve se diferenciar dos confrontos contra inimigos grandes, priorizando a atenção ao ambiente e a prevenção de surpresas.

#### Subchefe 3 — Jason Voorhees

**Origem:** *Sexta-Feira 13* (*Friday the 13th*).

**Estilo:** sobrevivência extrema.

Jason aparece em um **caso secreto**, desbloqueado por condições especiais ainda a serem definidas.

- Um inimigo excepcionalmente resistente e perigoso.
- Recursos limitados e necessidade de preparação.
- Fugas, exploração e uso estratégico do ambiente.
- Um desafio mais difícil que os confrontos comuns.

Jason é concebido como uma ameaça superior aos chefes convencionais. Por isso, seu caso deve ser opcional e especialmente desafiador, sem comprometer o equilíbrio da progressão principal.

#### Subchefe 4 — Johan Liebert

**Origem:** anime e mangá *Monster*.

**Estilo:** investigação, manipulação psicológica e diálogos.

Johan representa uma ameaça humana cuja principal força está na inteligência e na manipulação de outras pessoas.

- Investigação de crimes e desaparecimentos.
- Interrogatórios e análise de depoimentos.
- Descoberta de contradições e relações entre personagens.
- Escolhas de diálogo que influenciam o andamento da missão.
- Possibilidade de evitar confrontos por meio de uma investigação bem conduzida.

A missão deve priorizar o raciocínio e a descoberta da verdade, em vez de transformar Johan em um chefe de combate convencional.

#### Subchefe 5 — Monstro de Frankenstein

**Origem:** *Frankenstein*, de Mary Shelley, e suas adaptações.

**Estilo:** horror científico, combate e escolhas morais.

A criatura é resultado de uma experiência científica e apresenta grande força física. Apesar de sua aparência ameaçadora, sua história pode explorar o sofrimento, a rejeição e as consequências de sua criação.

- Investigação de um laboratório ou local relacionado à experiência.
- Descoberta da origem da criatura.
- Exploração de registros e evidências científicas.
- Combate contra um inimigo forte e resistente.
- Possibilidade de encontrar uma solução que não dependa necessariamente de matar a criatura.

O verdadeiro responsável pela tragédia pode ser o criador, permitindo que o jogador questione quem deve ser responsabilizado pelos acontecimentos.

---

## 5. Cenário

O jogo se passa nas diferentes áreas de **Cine City**, uma metrópole comum com alguns easter eggs que fazem referência ao cinema.

- O objetivo final de cada caso principal é localizar e enfrentar seu antagonista.
- As missões secundárias podem acontecer em bairros, edifícios abandonados, laboratórios e outras áreas específicas.
- O caso secreto de Jason pode utilizar uma área isolada da cidade, como uma floresta.
- Os ambientes devem contribuir para a identidade de cada missão.
- A cidade deve permitir exploração sem ultrapassar os limites definidos para o mapa.

### Obtenção de itens

Os itens podem ser obtidos de três formas:

- Entregues por NPCs.
- Encontrados em cenas de crime e locais exploráveis.
- Deixados por inimigos ou descobertos durante missões.

---

## 6. Progressão e Recompensas

| Recurso | Formato inicial | Como obter |
|---|---|---|
| Experiência | EXP: 0 | Derrotar inimigos e completar missões |
| Dinheiro | R$ 0,00 | Completar missões, derrotar inimigos e participar de eventos paralelos |
| Progresso do caso | 0% | Coletar pistas, cumprir objetivos e avançar na investigação |

As missões secundárias podem conceder dinheiro, experiência, equipamentos ou informações úteis para a investigação.

O progresso do caso deve refletir os objetivos concluídos, e não apenas a quantidade de inimigos derrotados.

---

## 7. Sistema de Vida

- **Vida inicial:** `10 + Vigor inicial`.
- A vida máxima aumenta conforme o atributo Vigor evolui.
- O jogador perde vida ao ser atacado por inimigos ou sofrer efeitos como envenenamento e sangramento.
- Itens de recuperação podem restaurar pontos de vida, conforme suas regras específicas.
- Ao chegar a zero PV, o jogador perde a partida ou retorna ao ponto de recuperação definido pelo sistema de jogo.

---

## 8. Controles

| Tecla | Ação |
|---|---|
| ↑ (UP) | Mover para cima |
| ↓ (DOWN) | Mover para baixo |
| ← (LEFT) | Mover para a esquerda |
| → (RIGHT) | Mover para a direita |
| TAB | Abrir caderno de anotações |
| ESC | Abrir menu de pausa |
| SPACE | Ação / interagir |
| Q | Usar item |
| W | Atacar |

---

## 9. Fluxo do Jogo

1. O jogo começa com John em sua sala, onde escolhe o primeiro caso disponível.
2. Durante a jogabilidade normal, o jogador explora o mapa, enfrenta inimigos e interage com NPCs.
3. Os minigames de investigação e os puzzles diversificam a experiência.
4. O jogador coleta pistas e utiliza os atributos de John para superar desafios.
5. Ao concluir os objetivos de um caso, o jogador pode prender, derrotar ou neutralizar o antagonista, conforme as possibilidades da missão.
6. As missões secundárias podem ser descobertas durante a exploração ou por meio de NPCs e pistas.
7. O caso secreto de Jason é desbloqueado por condições especiais.
8. A conclusão dos casos principais conduz ao confronto final contra Jigsaw.
9. **Derrota:** os pontos de vida chegam a zero, conforme as regras de recuperação adotadas pelo jogo.
10. **Vitória:** todos os casos principais são resolvidos e o confronto final é concluído.

---

## 10. Regras

- Nem todos os itens terão acesso livre.
- O jogador não pode ultrapassar os limites da cidade.
- Nem todos os elementos do cenário são interativos.
- Não é possível fazer dois casos principais ao mesmo tempo.
- Missões secundárias podem ser aceitas e concluídas conforme as regras de disponibilidade definidas.
- Sprites que não fazem parte do chão não podem ser atravessados, salvo exceções programadas.
- O personagem não se movimenta enquanto o jogo estiver pausado.
- Só é possível comprar itens se o jogador tiver dinheiro suficiente.
- Algumas opções de diálogo podem depender dos atributos, das pistas encontradas ou de decisões anteriores.
- Nem toda situação exige combate: investigação e diálogo podem permitir soluções alternativas.
- Os poderes e as capacidades dos antagonistas devem ser adaptados ao equilíbrio e às limitações técnicas do jogo.

---

## 11. Estrutura do Projeto

Código e sprites ficam em arquivos separados, com organização por responsabilidade:

```text
arquivo-666/
├── codigo/
│   ├── mapa.py
│   ├── npcs.py
│   ├── protagonista.py
│   ├── viloes.py
│   └── main.py
└── sprites/
    ├── mapa/
    ├── npcs/
    ├── protagonista/
    └── viloes/
```
## 12. Andamento do jogo

- Analizando o que eu já possuo, fiz 3% do meu jogo. Pretendo acelerar o projeto o quanto antes.
- Não possuo 1/3 do que prometi.
- Mudei a documentação, poucas mudanças que fiz.
