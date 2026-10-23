#!/usr/bin/env python3
# Gera <pagina>-envio.html: arquivo único para enviar ao cliente, com imagens (jpg, png, svg) e fontes embutidas.
# Uso: python3 envio.py --page <arquivo.html> [--w 1800 --q 76] [--sem-fontes]
import argparse, base64, os, re, subprocess, tempfile, urllib.request

ap = argparse.ArgumentParser()
ap.add_argument('--page', required=True); ap.add_argument('--w', type=int, default=1800); ap.add_argument('--q', type=int, default=76)
ap.add_argument('--sem-fontes', action='store_true', help='mantém as fontes vindo do Google Fonts (arquivo menor, precisa de internet)')
ap.add_argument('--out')
a = ap.parse_args()
abs_ = os.path.abspath(a.page); d = os.path.dirname(abs_)
tmp = os.path.join(tempfile.gettempdir(), 'intentive-envio'); os.makedirs(tmp, exist_ok=True)
t = open(abs_, encoding='utf-8').read()
b64 = lambda b: base64.b64encode(b).decode()

try:  # Windows (ou qualquer sistema com Pillow); no Mac sem Pillow, usa o sips
    from PIL import Image
except ImportError:
    Image = None

def largura(p):
    if Image: return Image.open(p).size[0]
    return int(re.search(r'pixelWidth: (\d+)', subprocess.run(['sips', '-g', 'pixelWidth', p], capture_output=True, text=True).stdout)[1])

def reduz(src, o, w, jpg):
    if Image:
        im = Image.open(src); w = min(w, im.size[0]); im = im.resize((w, round(w * im.size[1] / im.size[0])), Image.LANCZOS)
        im.convert('RGB').save(o, 'JPEG', quality=a.q) if jpg else im.save(o, 'PNG', optimize=True)
    elif jpg:
        subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', str(a.q), '--resampleWidth', str(min(w, largura(src))), src, '--out', o], check=True, capture_output=True)
    else:
        subprocess.run(['sips', '--resampleWidth', str(min(w, largura(src))), src, '--out', o], check=True, capture_output=True)

refs = list(dict.fromkeys(re.findall(r'(?:img|svg)/[\w\-.]+\.(?:jpg|jpeg|png|svg)', t)))
for r in refs:
    src = os.path.join(d, r); ext = r.rsplit('.', 1)[1].lower(); o = os.path.join(tmp, os.path.basename(r))
    if ext == 'svg':
        svg = open(src, encoding='utf-8').read()  # enxuga: casas decimais (1 basta no tamanho em que aparece) e espaços
        svg = re.sub(r'(\d\.\d)\d+', r'\1', svg); svg = re.sub(r'<!--.*?-->', '', svg, flags=re.S); svg = re.sub(r'\s+', ' ', svg)
        uri = 'data:image/svg+xml;base64,' + b64(svg.encode())
    elif ext == 'png':  # recortes com transparência: mantém PNG, só reduz a largura
        reduz(src, o, min(1400, a.w), False)
        uri = 'data:image/png;base64,' + b64(open(o, 'rb').read())
    else:
        reduz(src, o, a.w, True)
        uri = 'data:image/jpeg;base64,' + b64(open(o, 'rb').read())
    t = t.replace(r, uri)

if not a.sem_fontes:  # baixa o CSS do Google Fonts e embute só os arquivos latinos
    ua = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'}
    for href in re.findall(r'<link rel="stylesheet" href="(https://fonts\.googleapis\.com/[^"]+)">', t):
        css = urllib.request.urlopen(urllib.request.Request(href.replace('&amp;', '&'), headers=ua)).read().decode()
        blocos = re.findall(r'/\* ([\w-]+) \*/\s*(@font-face\s*\{[^}]*\})', css)
        keep = []
        for sub, bl in blocos:
            if sub not in ('latin', 'latin-ext'): continue
            u = re.search(r'url\((https://[^)]+)\)', bl)[1]
            keep.append(bl.replace(u, 'data:font/woff2;base64,' + b64(urllib.request.urlopen(urllib.request.Request(u, headers=ua)).read())))
        t = t.replace(f'<link rel="stylesheet" href="{href}">', '<style>\n' + '\n'.join(keep) + '\n</style>')
    t = re.sub(r'<link rel="preconnect"[^>]*>\n?', '', t)

if not re.match(r'\s*<!doctype', t, re.I):  # a página do artifact vem sem esqueleto; o navegador infere head e body
    t = '<!doctype html>\n<html lang="pt-BR">\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n' + t

out = a.out or re.sub(r'\.html$', '-envio.html', abs_)
open(out, 'w', encoding='utf-8').write(t)
print(f'{out}  ({os.path.getsize(out) / 2**20:.1f} MB, {len(refs)} arquivos)')
