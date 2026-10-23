# Encaixa uma tela renderizada na tela verde de uma cena de mockup (homografia em CSS matrix3d).
# Edite CENAS com os seus arquivos e os cantos medidos; gera compor-<nome>.html ao lado; capture com cdp no tamanho da cena.
import pathlib, json
HERE = pathlib.Path(__file__).parent
CENAS = {
    # cena, tela, cantos medidos na tela verde (TL, TR, BR, BL), raio dos cantos da tela em px da tela, folga em px da cena
    'monitor': ('cena/monitor-limpo.jpg', 'cena/tela-desktop.jpg', [(665.1, 215.1), (2016.8, 208.7), (2018.8, 995.7), (649.2, 1001.2)], 0, 2.0),
    'celular': ('cena/celular-limpo.jpg', 'cena/tela-celular.jpg', [(1341.1, 137.3), (1883.2, 131.4), (1878.5, 1304.0), (1340.9, 1304.0)], 62, 1.5),
}
for nome, (cena, tela, cantos, raio, folga) in CENAS.items():
    html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0}}html,body{{background:#000;overflow:hidden}}
.c{{position:relative;width:2688px;height:1520px}}.c>img{{position:absolute;inset:0;width:100%;height:100%}}
.t{{position:absolute;left:0;top:0;transform-origin:0 0;overflow:hidden;border-radius:{raio}px}}
.t img{{display:block;width:100%;height:100%}}
.t:after{{content:'';position:absolute;inset:0;background:linear-gradient(115deg,rgba(255,255,255,.07) 0%,rgba(255,255,255,0) 38%),linear-gradient(0deg,rgba(0,0,0,.05),rgba(0,0,0,0) 30%)}}
</style></head><body><div class="c"><img src="{cena}"><div class="t" id="t"><img id="s" src="{tela}"></div></div>
<script>
var P={json.dumps(cantos)},F={folga};
// afasta os cantos do centro para cobrir a franja verde
var cx=(P[0][0]+P[1][0]+P[2][0]+P[3][0])/4,cy=(P[0][1]+P[1][1]+P[2][1]+P[3][1])/4;
P=P.map(function(p){{var dx=p[0]-cx,dy=p[1]-cy,l=Math.hypot(dx,dy);return [p[0]+dx/l*F*1.4,p[1]+dy/l*F*1.4]}});
function solve(A,b){{var n=b.length;for(var i=0;i<n;i++){{var m=i;for(var k=i+1;k<n;k++)if(Math.abs(A[k][i])>Math.abs(A[m][i]))m=k;var t=A[i];A[i]=A[m];A[m]=t;t=b[i];b[i]=b[m];b[m]=t;for(var k=i+1;k<n;k++){{var f=A[k][i]/A[i][i];for(var j=i;j<n;j++)A[k][j]-=f*A[i][j];b[k]-=f*b[i]}}}}var x=new Array(n);for(var i=n-1;i>=0;i--){{var s=b[i];for(var j=i+1;j<n;j++)s-=A[i][j]*x[j];x[i]=s/A[i][i]}}return x}}
var s=document.getElementById('s');
function go(){{var w=s.naturalWidth,h=s.naturalHeight,t=document.getElementById('t');t.style.width=w+'px';t.style.height=h+'px';
var src=[[0,0],[w,0],[w,h],[0,h]],A=[],b=[];
for(var i=0;i<4;i++){{var x=src[i][0],y=src[i][1],u=P[i][0],v=P[i][1];A.push([x,y,1,0,0,0,-u*x,-u*y]);b.push(u);A.push([0,0,0,x,y,1,-v*x,-v*y]);b.push(v)}}
var H=solve(A,b);t.style.transform='matrix3d('+[H[0],H[3],0,H[6],H[1],H[4],0,H[7],0,0,1,0,H[2],H[5],0,1].join(',')+')';document.body.dataset.ok=1}}
if(s.complete)go();else s.onload=go;
</script></body></html>'''
    (HERE / f'compor-{nome}.html').write_text(html, encoding='utf-8')
print('ok')
