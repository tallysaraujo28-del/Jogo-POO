# Arquivo: 666 — Caso 01: Halloween

## Executar

Instale o Python 3 e as dependências:

```bash
python -m pip install pygame pillow
```

Entre na pasta `Arquivo_666_com_casas` e execute:

```bash
python main.py
```

O botão **Jogar** abre a escolha do visual do John: careca, com cabelo ou com chapéu. As três opções usam as sprite-sheets originais.

## Controles

| Controle | Ação |
| --- | --- |
| WASD / setas | Mover John |
| Shift | Correr |
| E / Enter / Espaço | Conversar, investigar ou avançar diálogos |
| N / Tab / botão NOTAS | Abrir e fechar o bloco de notas |
| Esc | Fechar janela de diálogo/notas ou voltar ao menu |
| 1 / clique | Disparo básico com Glock |
| 2 / clique | Tiro preciso com Glock |

## Missão

Converse com os NPCs na cidade, encontre o Dr. Samuel J. Loomis e investigue o corpo. Siga ao departamento de polícia e procure Michael Myers. Para identificá-lo, primeiro é necessário falar com Loomis e ao menos um policial. No combate, John usa Glock e Michael usa faca; cada um possui ataque básico e habilidade mais forte. A missão termina quando a vida de um dos dois chega a zero.

## Artes

Na pasta `Artes`, novas imagens incluem Dr. Loomis (64×64), quatro NPCs estáticos (64×64), corpo ferido (64×64) e a folha complementada de Michael (14 quadros de 64×64). O arquivo `gerar_artes.py` recria os NPCs, o corpo e a folha complementar do Michael usando Pillow, caso queira modificar as cores.

**Observação:** o combate é um protótipo simples por turnos; o tiro preciso não consome munição nesta versão.
