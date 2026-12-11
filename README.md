# Arquivo: 666

## 1. Visão Geral

**Arquivo: 666** é um jogo de investigação criminal, ação e terror, ambientado na cidade fictícia de **Cine City**. O protagonista, **John Souza**, é um investigador criminal da Polícia Federal encarregado de investigar um homicídio e localizar um assassino conhecido como Michael Myers.

O jogo possui uma estética em pixel art, com uma ambientação noturna inspirada na cidade de Haddonfield, do filme Halloween.

- **Gênero:** Investigação / Ação / Terror / RPG
- **Plataforma:** PC (Windows)
- **Linguagem:** Python
- **Biblioteca:** Pygame
- **Estilo gráfico:** Pixel Art 2D
- **Perspectiva:** Top-down
- **Paradigma:** Programação Orientada a Objetos (POO)

---

## 2. Objetivo do Jogo

O jogador precisa solucionar um caso de homicídio ocorrido em Cine City, identificando o responsável e neutralizando a ameaça.

Para concluir o caso, o jogador deve:

- Explorar a cidade.
- Conversar com policiais e testemunhas.
- Coletar informações sobre o suspeito.
- Investigar o corpo encontrado.
- Consultar o bloco de notas.
- Localizar Michael Myers.
- Derrotar Michael Myers em combate.

---

## 3. Personagem Principal

**John Souza** é um investigador criminal da Polícia Federal com quatro anos de serviço. Apesar da experiência, é um pouco incompetente, o que dá um tom de humor e humanidade ao personagem.

### 3.1. Aparências

Antes de iniciar a partida, o jogador pode escolher entre três aparências do protagonista:

- John careca.
- John com cabelo.
- John com chapéu.

A escolha modifica apenas a aparência do personagem.

### 3.2. Movimentação

- Movimentação em quatro direções.
- Animações de caminhada.
- Sistema de corrida.
- Consumo e recuperação de fôlego.
- Sistema de colisões com construções.
- Câmera que acompanha o protagonista.

### 3.3. Status

| Status | Valor inicial | Descrição |
|---|---|---|
| Pontos de Vida (PV) | 50 | Saúde utilizada durante o combate |
| Fôlego | 420 | Utilizado durante a corrida |
| Velocidade | 4 | Velocidade normal de movimentação |

### 3.4. Atributos principais

| Atributo | Valor inicial |
|---|---|
| Força | 1 |
| Agilidade | 1 |
| Inteligência | 1 |
| Vigor | 3 |
| Sabedoria | 1 |

Os atributos estão definidos na classe `Protagonista`, localizada no arquivo `Prota.py`.

Atualmente, a Agilidade e o Vigor influenciam a velocidade e o fôlego do personagem. Os demais atributos ainda não possuem aplicação direta na jogabilidade.

---

## 4. Personagens Secundários (NPCs)

Os personagens secundários fornecem informações importantes para o andamento da investigação.

### Frank Hawkins

Policial responsável por fornecer informações sobre a movimentação de Michael Myers nas proximidades da cidade.

### Agente Ferreira

Agente que fornece informações sobre a possível localização do suspeito nas proximidades do Departamento de Polícia.

### Atendente Clara

Atendente que presenciou uma movimentação suspeita e fornece informações relevantes sobre o assassino.

### Testemunha Raul

Testemunha que ouviu gritos e fornece informações sobre o homicídio ocorrido na cidade.

### Dr. Samuel J. Loomis

Psiquiatra que conhece o passado de Michael Myers e auxilia John na identificação do assassino.

Seu depoimento é fundamental para liberar o confronto contra Michael.

---

## 5. Caso Principal

### Caso 01 — Halloween

**Antagonista:** Michael Myers.

**Estilo:** Investigação criminal, terror, exploração e combate.

Durante uma noite em Cine City, um homicídio coloca a cidade em alerta. John Souza é encarregado de investigar o ocorrido e descobrir a identidade do assassino.

Por meio dos depoimentos das testemunhas e dos policiais, John descobre informações sobre um homem mascarado que foi visto nas proximidades do Departamento de Polícia.

### 5.1. Michael Myers

Michael Myers é o principal antagonista do caso.

- Possui 55 pontos de vida.
- Permanece oculto durante o início da investigação.
- É revelado após a confirmação de sua identidade.
- Está localizado atrás do Departamento de Polícia.
- Possui ataques normais e especiais.
- Deve ser derrotado para concluir o caso.

Para revelar Michael Myers, o jogador precisa conversar com Dr. Samuel Loomis e pelo menos um dos policiais responsáveis pela investigação.

---

## 6. Sistema de Investigação

O sistema de investigação funciona por meio da exploração do mapa e da interação com personagens e evidências.

### Mecânicas

- Interação com NPCs.
- Diálogos sequenciais.
- Coleta de depoimentos.
- Investigação de evidências.
- Registro automático de pistas.
- Desbloqueio do confronto com o antagonista.

As informações coletadas durante a investigação são armazenadas no bloco de notas do protagonista.

### 6.1. Bloco de Notas

O bloco de notas é representado por uma sprite localizada no canto superior direito da tela.

O jogador pode utilizá-lo para consultar:

- Objetivos da investigação.
- Depoimentos coletados.
- Evidências encontradas.
- Informações sobre o suspeito.
- Andamento do caso.

O bloco pode ser aberto pelo teclado ou clicando diretamente em sua sprite.

---

## 7. Sistema de Combate

O combate acontece em turnos, seguindo um estilo tradicional de RPG.

Durante o confronto, John e Michael realizam ataques alternadamente.

### 7.1. Ataques de John

John utiliza uma pistola Glock durante o combate.

| Ataque | Dano |
|---|---|
| Disparo básico | 9 a 14 |
| Tiro preciso | 15 a 21 |

### 7.2. Ataques de Michael Myers

Michael utiliza uma faca durante o confronto.

| Ataque | Dano |
|---|---|
| Facada | 6 a 10 |
| Golpe brutal | 11 a 16 |

Michael possui aproximadamente 33% de chance de realizar um golpe brutal.

### 7.3. Vitória e Derrota

- **Vitória:** Michael Myers perde todos os seus pontos de vida e o caso é encerrado.
- **Derrota:** John perde todos os seus pontos de vida.

---

## 8. Cenário

O jogo se passa em um bairro de **Cine City**, inspirado na cidade fictícia de Haddonfield, apresentada na franquia Halloween.

O mapa possui dimensões de 3650 x 3650 pixels.

### Elementos do cenário

- Casas residenciais.
- Departamento de Polícia.
- Unidade de saúde (SUS).
- Cercas.
- Quintais.
- Gramados.
- Calçadas.
- Postes de iluminação.
- Folhas de outono.
- Corpo encontrado na cena do crime.

### 8.1. Sistema de Colisões

As construções possuem áreas de colisão que limitam a movimentação do protagonista.

Os gramados, quintais e calçadas permanecem acessíveis para exploração.

### 8.2. Estilo Visual

- Ambientação noturna.
- Sprites em pixel art.
- Personagens com dimensões de 96 x 96 pixels durante a exploração.
- Spritesheets com quadros de 64 x 64 pixels.
- Redimensionamento sem suavização para preservar a estética pixel art.

---

## 9. Interface

### 9.1. Menu Principal

O menu principal possui três opções:

- Jogar.
- Créditos.
- Sair.

Ao selecionar a opção Jogar, o jogador é direcionado para a escolha da aparência do protagonista.

### 9.2. Interface da Jogabilidade

Durante a exploração, a interface apresenta:

- Pontos de vida de John.
- Quantidade de pistas coletadas.
- Instruções dos controles.
- Ícone do bloco de notas.
- Caixas de diálogo com NPCs.

### 9.3. Interface de Combate

Durante o combate, a interface apresenta:

- Sprite de John.
- Sprite de Michael Myers.
- Pontos de vida dos combatentes.
- Opções de ataque.
- Mensagens sobre os acontecimentos do combate.

---

## 10. Trilha Sonora

O jogo utiliza músicas inspiradas na franquia Halloween para complementar sua ambientação.

| Momento | Música | Volume |
|---|---|---|
| Menu principal | Laurie's Theme | 55% |
| Seleção de personagem | Laurie's Theme | 55% |
| Exploração | Halloween Theme - Chrispy Remix | 40% |
| Combate | Halloween Theme - Chrispy Remix | 40% |

O gerenciamento das músicas é realizado pelo arquivo `Audio.py`.

As músicas são reproduzidas continuamente e alternadas automaticamente de acordo com a tela do jogo.

---

## 11. Controles

| Tecla | Ação |
|---|---|
| W ou ↑ | Mover para cima |
| S ou ↓ | Mover para baixo |
| A ou ← | Mover para a esquerda |
| D ou → | Mover para a direita |
| SHIFT | Correr |
| E | Interagir |
| SPACE | Interagir ou avançar diálogo |
| ENTER | Interagir ou avançar diálogo |
| TAB | Abrir ou fechar o bloco de notas |
| N | Abrir ou fechar o bloco de notas |
| ESC | Fechar interface ou retornar ao menu |
| 1 | Disparo básico durante o combate |
| 2 | Tiro preciso durante o combate |
| Botão esquerdo do mouse | Interagir com elementos da interface |

---

## 12. Fluxo do Jogo

1. O jogador inicia o jogo no menu principal.
2. Seleciona a opção Jogar.
3. Escolhe a aparência de John Souza.
4. Inicia a investigação em Cine City.
5. Explora o mapa e conversa com os NPCs.
6. Coleta depoimentos e investiga o corpo encontrado.
7. Consulta as informações registradas no bloco de notas.
8. Confirma a identidade de Michael Myers.
9. Localiza Michael atrás do Departamento de Polícia.
10. Inicia o combate contra o assassino.
11. Derrota Michael Myers e encerra o caso ou perde o confronto.

---

## 13. Regras

- O jogador não pode ultrapassar os limites do mapa.
- As áreas de colisão das construções não podem ser atravessadas.
- O jogador precisa estar próximo de um NPC para interagir.
- O protagonista não pode se movimentar durante os diálogos.
- O protagonista não pode se movimentar enquanto o bloco de notas estiver aberto.
- A corrida consome fôlego.
- O fôlego é recuperado quando o protagonista não está correndo.
- Michael Myers permanece oculto até que sua identidade seja confirmada.
- O combate acontece em turnos.
- A partida termina quando John ou Michael perde todos os seus pontos de vida.

---

## 14. Estrutura do Projeto

```text
Jogo POO/
├── Artes/
│   ├── Sprites dos protagonistas
│   ├── Sprites dos NPCs
│   ├── Sprites de Michael Myers
│   ├── Sprites das construções
│   ├── Tilesets
│   ├── Mapa
│   └── Sprite do bloco de notas
│
├── main.py
├── Menu.py
├── Inicio.py
├── Prota.py
├── Mapa.py
├── Audio.py
├── fundo.jpg
├── John_Carpenter_Alan_Howarth_-_Laurie_s_Theme_(mp3.pm).mp3
├── Chrispy_-_Halloween_Theme_Remix_(mp3.pm).mp3
└── README.md
```

### Responsabilidades dos arquivos

| Arquivo | Responsabilidade |
|---|---|
| main.py | Inicialização do jogo |
| Menu.py | Menu principal e seleção de personagem |
| Inicio.py | Jogabilidade, investigação, diálogos e combate |
| Prota.py | Classe e atributos do protagonista |
| Mapa.py | Construção do mapa e sistema de colisões |
| Audio.py | Gerenciamento da trilha sonora |
| Artes/ | Armazenamento dos recursos gráficos |

---

## 15. Instalação e Execução

### Requisitos

- Python 3
- Pygame

### Instalação do Pygame

```bash
pip install pygame
```

### Executar o jogo

Abra o terminal na pasta principal do projeto e execute:

```bash
python main.py
```

---

## 16. Andamento do Jogo

### Funcionalidades implementadas

- [x] Menu principal.
- [x] Tela de créditos.
- [x] Seleção de personagem.
- [x] Movimentação do protagonista.
- [x] Animações de caminhada.
- [x] Sistema de corrida e fôlego.
- [x] Câmera dinâmica.
- [x] Mapa explorável.
- [x] Sistema básico de colisões.
- [x] Ambientação noturna.
- [x] Sprites dos personagens secundários.
- [x] Interação com NPCs.
- [x] Sistema de diálogos.
- [x] Investigação de evidências.
- [x] Registro de pistas.
- [x] Bloco de notas.
- [x] Desbloqueio de Michael Myers.
- [x] Combate em turnos.
- [x] Sistema de vitória e derrota.
- [x] Trilha sonora do menu.
- [x] Trilha sonora da jogabilidade.
- [x] Primeiro caso — Halloween.

---

## 17. Créditos

**Desenvolvedor:** Tallys Rafael Silva de Araújo.

**Projeto:** Trabalho de Programação Orientada a Objetos (POO).

**Tecnologias:** Python e Pygame.

**Inspiração:** Franquia cinematográfica Halloween.

Os personagens e as músicas pertencentes à franquia Halloween
são propriedades de seus respectivos titulares de direitos autorais.

Este projeto foi desenvolvido para fins acadêmicos e educacionais,
sem finalidade comercial.
