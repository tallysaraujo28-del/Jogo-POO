"""Gera sprites complementares de 64x64 e amplia a folha do Michael."""
from pathlib import Path
from PIL import Image, ImageDraw

PASTA = Path(__file__).parent / 'Artes'

def npc(nome, pele, roupa, cabelo, detalhe=''):
    im = Image.new('RGBA', (64, 64))
    d = ImageDraw.Draw(im)
    d.rectangle((25, 49, 32, 61), fill='#242733')
    d.rectangle((34, 49, 41, 61), fill='#242733')
    d.rectangle((20, 26, 45, 49), fill=roupa, outline='#10131c', width=2)
    d.rectangle((16, 29, 21, 44), fill=roupa)
    d.rectangle((45, 29, 50, 44), fill=roupa)
    d.rectangle((16, 43, 21, 47), fill=pele)
    d.rectangle((45, 43, 50, 47), fill=pele)
    d.ellipse((24, 7, 41, 28), fill=pele, outline='#2b2224', width=2)
    d.polygon([(23, 15), (24, 8), (30, 5), (40, 7), (43, 15), (39, 12), (29, 12)], fill=cabelo)
    d.point((29, 18), fill='#17171d'); d.point((37, 18), fill='#17171d')
    if detalhe == 'badge': d.rectangle((38, 31, 41, 35), fill='#ebc451')
    if detalhe == 'tie': d.polygon([(31, 29), (35, 29), (34, 41), (32, 41)], fill='#af2c37')
    im.save(PASTA / nome)

def morto():
    im = Image.new('RGBA', (64, 64)); d = ImageDraw.Draw(im)
    d.ellipse((8, 19, 28, 39), fill='#b58c72', outline='#352a30', width=2)
    d.polygon([(24, 17), (48, 20), (48, 45), (23, 42)], fill='#69717a')
    d.line([(26, 23), (44, 39)], fill='#8d2536', width=3)
    d.line([(32, 39), (41, 28)], fill='#a33a43', width=2)
    d.rectangle((45, 22, 61, 30), fill='#2f3541')
    d.rectangle((45, 34, 61, 43), fill='#2f3541')
    d.line([(17, 26), (21, 26)], fill='#29222a', width=2)
    d.line([(27, 43), (21, 57)], fill='#b58c72', width=5)
    d.line([(36, 19), (31, 7)], fill='#b58c72', width=5)
    im.save(PASTA / 'Corpo encontrado 64x64.png')

def completar_michael():
    origem = Image.open(PASTA / 'Michael Myes.png').convert('RGBA')
    saida = Image.new('RGBA', (896, 64))
    for i in range(14):
        quadro = origem.crop(((i % 4) * 64, 0, (i % 4 + 1) * 64, 64))
        if i >= 8: quadro = quadro.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        saida.paste(quadro, (i * 64, 0))
    saida.save(PASTA / 'Michael Myes completo.png')

if __name__ == '__main__':
    npc('NPC policial.png', '#bf8d6d', '#233c61', '#1c1d26', 'badge')
    npc('NPC atendente.png', '#e2a783', '#557b83', '#4d302b')
    npc('NPC testemunha.png', '#a46c50', '#805d43', '#252025')
    npc('NPC investigador.png', '#e0ae8d', '#424957', '#6a4c38', 'tie')
    morto()
    completar_michael()
