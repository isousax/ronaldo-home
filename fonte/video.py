# video narrado e melhorias trazidas da Casa V25. roda depois de montar.py. uso: python3 video.py site
import sys,json,re,shutil,os
O=sys.argv[1]; H=os.path.dirname(os.path.abspath(__file__))+'/video/'; s=open(O+'/index.html').read(); L=lambda n:open(H+n).read()
def R(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:120]); s=s.replace(a,b)
def E(a,z,b):
    global s; assert s.count(a)==1,(s.count(a),a[:90]); i=s.index(a); j=s.index(z,i); s=s[:i]+b+s[j:]
V25=L('v25-pedacos.json'); V25=json.loads(V25); CRED=L('credito.txt').strip()
# ---------- ceu com nuvens leves e sombra leve no celular
R("varying vec3 p;void main(){float h=normalize(p).y;gl_FragColor","varying vec3 p;float a1(vec2 q){return fract(sin(dot(q,vec2(12.98,78.23)))*43758.5);}float a2(vec2 q){vec2 i=floor(q),f=fract(q);f=f*f*(3.-2.*f);return mix(mix(a1(i),a1(i+vec2(1,0)),f.x),mix(a1(i+vec2(0,1)),a1(i+vec2(1,1)),f.x),f.y);}float a3(vec2 q){return .5*a2(q)+.26*a2(q*2.1+7.)+.15*a2(q*4.3+3.)+.09*a2(q*8.7);}void main(){float h=normalize(p).y;gl_FragColor")
R("if(uNo>.5){vec3 d=normalize(p);","if(h>.02){vec3 d=normalize(p);vec2 q=d.xz/(d.y+.16)*1.25;float n=smoothstep(.50,.78,a3(q))*smoothstep(.02,.20,h);gl_FragColor.rgb=mix(gl_FragColor.rgb,vec3(.97,.975,.98),n*.75);}if(uNo>.5){vec3 d=normalize(p);")
R("L.shadow.mapSize.set(4096,4096)","L.shadow.mapSize.setScalar(matchMedia('(pointer:coarse)').matches?2048:4096)")
# ---------- video
i=s.index("let tour=null;const TS=["); j=s.index("const WB=SP.map",i)
s=s[:i]+L('passeio.js').replace('__NARR__',L('narr.json')).replace('__CAM__',L('camera.js')).replace('__OBRA__',L('obra.js')).replace('__CRED__',CRED and ' '+CRED)+s[j:]
i=s.index('<div id="tb" hidden>'); j=s.index('<i id="ti"></i></div>',i)+len('<i id="ti"></i></div>'); s=s[:i]+V25['tb']+s[j:]
R("</style></head>",V25['css']+V25['cssvd']+"</style></head>")
R("if(k=='Escape'){if(tour)fimP();","if(tour&&(k==' '||k=='ArrowRight'||k=='ArrowLeft')){if(e.target.tagName=='BUTTON'&&k==' ')return;e.preventDefault();$(k==' '?'t1':k=='ArrowRight'?'t2':'t0').click();return}if(k=='Escape'){if(tour)fimP();")
R("$('pg').onclick=()=>passeio();","$('pg').onclick=()=>passeio();$('e0').onclick=()=>{fimP(1);pane('com')};$('e1').onclick=()=>passeio(0);$('e2').onclick=()=>fimP();{const v=$('vd'),mn=Math.round(PS.reduce((a,q)=>a+q.D,0)/60);$('vt').textContent=`Conheça a casa em ${mn} minutos, com narração.`;const ab=()=>{v.hidden=location.hash!='#video'||!!tour};ab();addEventListener('hashchange',ab);v.querySelector('.pl_').onclick=()=>{v.hidden=true;passeio()};v.querySelector('.ex').onclick=()=>{v.hidden=true}}")
R('<h1 style="position:absolute',V25['vd'].replace('Casa V25','Ronaldo Home')+'<h1 style="position:absolute')
R('Passeio guiado</button>','Assistir ao vídeo da casa</button>')
R("#stage.tour #tl,#stage.tour #tags{display:none}","#stage.tour #tl,#stage.tour #tags .tag:not(.vt){display:none}#tags .vt{background:#1d1b19;color:#fff;font-size:15px;font-weight:650;padding:5px 11px;border-radius:7px;border:0;box-shadow:0 2px 10px #0006;transition:none}")
R("window.__t={","window.__t={PS,SOM,PF_,et_:()=>[et,flt,fase,noite,!!walk,!!tour],info:()=>[r.info.programs.length,r.info.render.calls],quadro:(i,f)=>{const q=PS[i];cena(i,1);tour.p=true;tour.t=f*q.D;tour.s=null;pose(tour.t,1);if(noite)luzes();pose(tour.t,1)},")
R("SP,FS,TS,D,","SP,FS,D,")
# de noite, no video, acendem as luzes perto do que a camera mostra, e nao perto dela
R("dist=p=>Math.hypot(c.position.x-p[0],(c.position.y-p[2])*2.2,-c.position.z-p[1]);","dist=p=>{const o=tour?.lp||c.position;return Math.hypot(o.x-p[0],(o.y-p[2])*(tour?.5:2.2),-o.z-p[1])};")
# ---------- a porta da frente abre quando alguem chega perto, andando
R("c.position.set(walk.x,walk.z+1.6,-walk.y);","if(!lisa||1)PF_(1-liso(1.5,2.6,Math.hypot(walk.x-5.85,walk.y-5.08)));c.position.set(walk.x,walk.z+1.6,-walk.y);")
R("const stopWalk=n=>{walk=null;","const stopWalk=n=>{walk=null;PF_(0);")
# ---------- espelhos dos banheiros: uma foto do comodo, tirada quando alguem chega perto
D=json.load(open(O+'/model.json')); ES={}
for p in D['P']:
    if p[0]=='b' and p[-2]=='cristal' and re.match('deco[12]$',p[-1]) or p[-2].startswith('espelho'):
        n=f'espelho{len(ES)+1}'; x,y=(p[1]+p[4])/2,(p[2]+p[5])/2; ES[n]=[round(x+.75,2),round(y,2),1.7] if p[4]-p[1]<.1 else [round(x,2),round(y+.8,2),1.7]; p[-2]=n; D['M'][n]='ffffff'
assert len(ES)==3,ES
json.dump(D,open(O+'/model.json','w'),ensure_ascii=False,separators=(',',':'))
R("const mat=k=>M[k]??=","const claro_=t=>{r.setClearColor('#c9d3d6');for(let i=0;i<6;i++){r.setRenderTarget(t,i);r.clear()}r.setRenderTarget(null);r.setClearColor(0);return t};const ESP="+json.dumps(ES)+";const mat=k=>M[k]??=ESP[k]?new T.MeshBasicMaterial({color:'#e9eeee',envMap:(ESP[k].rt=claro_(new T.WebGLCubeRenderTarget(to_?256:512))).texture,clippingPlanes:planes}):")
R("const PC=new T.Plane(","const to_=matchMedia('(pointer:coarse)').matches;const PC=new T.Plane(")
R("const render=()=>{","let espO=false;const espelhos=()=>{if(espO||!(walk||tour))return;for(const k in ESP){const e=ESP[k],m=M[k];if(!m||Math.hypot(c.position.x-e[0],-c.position.z-e[1])>4.5||Math.abs(c.position.y-e[2])>1.6)continue;const q=[noite,et,fase].join();if(e.q==q)continue;e.q=q;e.cc??=new T.CubeCamera(.12,60,e.rt);e.cc.position.set(e[0],e[2],-e[1]);m.visible=false;espO=true;const n_=PC.normal.clone(),k_=PC.constant;PC.normal.set(0,-1,0);PC.constant=999;try{e.cc.update(r,s)}finally{espO=false;PC.normal.copy(n_);PC.constant=k_;m.visible=true}}};const render=()=>{espelhos();")
# ---------- pagina leve: um so programa de sombreamento por grupo de material, PDF e DXF so quando pedem, fonte e modelo sem travar
E("if(!gl)m.onBeforeCompile=h=>{h.uniforms.uCut=uCut;","Object.assign(D.M,{movel:",V25['leve']); E("const PT_=k=>","\n","")
R("r.localClippingEnabled=true;","r.localClippingEnabled=true;r.debug.checkShaderErrors=/[?&]erros/.test(location.search);")
R("return r.arrayBuffer()});let p=get();p.catch(()=>{});","return r.arrayBuffer()});let p=null;const ja=()=>{if(!p){p=get();p.catch(()=>{})}return p};new IntersectionObserver((e,o)=>{if(e.some(q=>q.isIntersecting)){o.disconnect();ja()}}).observe(b);")
R("try{a=await p}catch(e){","try{a=await ja()}catch(e){")
f=[l for l in re.findall(r'<link[^>]*>',s) if 'fonts.googleapis.com/css' in l]; assert len(f)==1; R(f[0],f[0][:-1]+' media="print" onload="this.media=\'all\'">')
R("</title>","</title>\n<link rel=\"modulepreload\" href=\"./lib/three.js\"><link rel=\"modulepreload\" href=\"./lib/orbit.js\"><link rel=\"preload\" as=\"fetch\" crossorigin href=\"model.json\">")
for x in('V25','my-home','casa-cores'): assert x not in s,x
os.makedirs(O+'/voz',exist_ok=True); N=json.load(open(H+'narr.json'))
for k in N: shutil.copy(H+f'mp3/{k}.mp3',O+f'/voz/{k}.mp3')
open(O+'/index.html','w').write(s); print('video.py ok',len(N),'cenas',round(sum(v[0] for v in N.values())),'s de fala')
