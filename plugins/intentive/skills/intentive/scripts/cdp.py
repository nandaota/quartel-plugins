#!/usr/bin/env python3
# Versão Mac de cdp.ps1: abre a página no Chrome sem janela, rola até cada posição ("1200" ou "#id+offset" ou "#id%0.5" = fração do trecho rolável) e captura a tela.
# Uso: python3 cdp.py --page <arquivo.html> --name <prefixo> [--w 1440 --h 900 --ys "0,#secao+300" --wait 900 --mobile 0]
import argparse, base64, json, os, re, socket, struct, subprocess, tempfile, time, urllib.request, pathlib

ap = argparse.ArgumentParser()
ap.add_argument('--page', required=True); ap.add_argument('--name', required=True)
ap.add_argument('--w', type=int, default=1440); ap.add_argument('--h', type=int, default=900)
ap.add_argument('--ys', default='0'); ap.add_argument('--wait', type=int, default=900); ap.add_argument('--mobile', type=int, default=0)
a = ap.parse_args()

chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
sp = os.environ.get('INTENTIVE_SHOTS') or os.path.join(tempfile.gettempdir(), 'intentive-shots'); os.makedirs(sp, exist_ok=True)
url = pathlib.Path(a.page).resolve().as_uri()
port = 9333
prof = os.path.join(sp, 'chrome-prof')
p = subprocess.Popen([chrome, '--headless=new', '--disable-gpu', '--hide-scrollbars', f'--remote-debugging-port={port}', f'--user-data-dir={prof}',
                      '--allow-file-access-from-files', '--no-first-run', '--no-default-browser-check', 'about:blank'],
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
tgt = None
for _ in range(40):
    time.sleep(0.25)
    try: tgt = next(t for t in json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json')) if t['type'] == 'page'); break
    except Exception: pass

# Cliente WebSocket mínimo (só biblioteca padrão)
m = re.match(r'ws://([^:/]+):(\d+)(/.*)', tgt['webSocketDebuggerUrl'])
s = socket.create_connection((m[1], int(m[2])))
s.sendall((f'GET {m[3]} HTTP/1.1\r\nHost: {m[1]}:{m[2]}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n'
           f'Sec-WebSocket-Key: {base64.b64encode(os.urandom(16)).decode()}\r\nSec-WebSocket-Version: 13\r\n\r\n').encode())
hdr = b''
while b'\r\n\r\n' not in hdr: hdr += s.recv(1)

def recvn(n):
    b = b''
    while len(b) < n: b += s.recv(n - len(b))
    return b

def ws_send(txt):
    d = txt.encode(); mk = os.urandom(4); n = len(d)
    h = b'\x81' + (bytes([0x80 | n]) if n < 126 else bytes([0xFE]) + struct.pack('>H', n) if n < 65536 else bytes([0xFF]) + struct.pack('>Q', n))
    s.sendall(h + mk + bytes(c ^ mk[i % 4] for i, c in enumerate(d)))

def ws_recv():
    out = b''
    while True:
        b0, b1 = recvn(2); n = b1 & 0x7F
        if n == 126: n = struct.unpack('>H', recvn(2))[0]
        elif n == 127: n = struct.unpack('>Q', recvn(8))[0]
        out += recvn(n)
        if b0 & 0x80: return out.decode()

cid = 0
def send(method, params):
    global cid; cid += 1
    ws_send(json.dumps({'id': cid, 'method': method, 'params': params}))
    while True:
        o = json.loads(ws_recv())
        if o.get('id') == cid: return o

send('Emulation.setDeviceMetricsOverride', {'width': a.w, 'height': a.h, 'deviceScaleFactor': 1, 'mobile': bool(a.mobile)})
send('Page.enable', {})
send('Page.navigate', {'url': url})
time.sleep(2.5)
for y in a.ys.split(','):
    js = ("(async()=>{await document.fonts.ready;var y='%s',v;if(y[0]=='#'){var m=y.slice(1).match(/^([\\w-]+)([+%%])?(.*)$/),e=document.getElementById(m[1]),"
          "t=e.getBoundingClientRect().top+scrollY;v=m[2]=='%%'?t+(e.offsetHeight-innerHeight)*(+m[3]):t+(+(m[3]||0))}else v=+y;scrollTo(0,v);"
          "dispatchEvent(new Event('scroll'));return scrollY})()") % y
    send('Runtime.evaluate', {'expression': js, 'awaitPromise': True})
    time.sleep(a.wait / 1000)
    shot = send('Page.captureScreenshot', {'format': 'png'})
    tag = re.sub(r'[^\w]', '_', y)
    out = os.path.join(sp, f'{a.name}-{tag}.png')
    open(out, 'wb').write(base64.b64decode(shot['result']['data']))
    print(out)
s.close()
p.terminate()
try: p.wait(5)
except Exception: p.kill()
