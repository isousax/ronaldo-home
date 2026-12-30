"""Monta site/index.html: a página do 3D da V25 (menu, luz, materiais, corte, passeio, medir) com o modelo e os textos da Ronaldo Home."""
import re,json
L=open('/home/user/isousax/my-home/index.html').read().split('\n')
ln=lambda a,b=None:'\n'.join(L[a-1:(b or a)])
def sub(t,*rs):
    for a,b in rs:
        assert a in t,('não achei',a[:90]); t=t.replace(a,b)
    return t
PAG=json.load(open('w/paginas.json'))
head=sub(ln(1,73),('Casa V25: 3D e caderno da obra','Ronaldo Home: 3D e caderno do projeto'))
head=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Casa térrea em L, em etapas, para um lote de 20 por 24 metros. Modelo 3D para girar, caminhar por dentro, medir, cortar, trocar cores e telhado, e ver as fases da obra. Traz o caderno do projeto em PDF e a planta em DXF.">',head)
head=sub(head,('<style>','<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 24 24%27%3E%3Cpath fill=%27%238a4f27%27 d=%27M2 12L12 4l10 8v8H2z%27/%3E%3C/svg%3E">\n<style>'),('</style></head>','#fdt{font-size:14px!important;margin:-4px 0 10px!important}#rg button:disabled,#rf button:disabled{opacity:.5;cursor:default}#re button{padding:0 2px;font-size:16px}#re small{font-size:12px}\n</style></head>'))
body=sub(ln(74,85),('>Casa V25</h1>','>Ronaldo Home</h1>'),
 ('<p id="ri" aria-live="polite"></p>','<p id="fdt">Estrutura, água e energia abrem quando o projeto delas estiver calculado.</p><p id="ri" aria-live="polite"></p>'),
 ('A frente da casa é voltada para o Leste.','A frente da casa é voltada para o Norte. O morro fica do lado direito, a oeste, e não entra nesta conta: de tarde, o sol some antes do que aparece aqui.'),('id="fr" value="90"','id="fr" value="13.2"'),
 ('<h2>Caderno da obra</h2>','<h2>Caderno do projeto</h2><p>É um estudo preliminar. As páginas da obra entram aqui conforme cada parte é calculada.</p>'),
 ('Toque em uma página para ampliar. Comece pela página 2.','Toque em uma página para ampliar.'))
body=re.sub(r'<p><a href="https://isousax.github.io/my-home/custos.html".*?</a></p>','',body)
cad=ln(86,101)
cad=re.sub(r'const N=\[.*?\];','const N='+json.dumps(PAG,ensure_ascii=False)+';',cad,count=1)
cad=re.sub(r'\[\["Antes de começar",0,10\].*?\]\]\.forEach','[["Estudo atual",0,N.length]].forEach',cad,count=1)
cad=sub(cad,("'caderno-pedreiro.pdf'","'caderno-ronaldo-home.pdf'"),("'plantas-v25.dxf'","'planta-ronaldo-home.dxf'"),('Baixar as plantas (DXF)','Baixar a planta (DXF)'))
js=[ln(102,112)]
js[0]=sub(js[0],('const uNo={value:0};','const uNo={value:0},uGr={value:new T.Color().setRGB(.80,.80,.77)};'),('uniforms:{uNo}','uniforms:{uNo,uGr}'),("fragmentShader:'uniform float uNo;","fragmentShader:'uniform float uNo;uniform vec3 uGr;"),('e.clear()}','e.clear();uGr.value.setRGB(.655,.77,.53)}'),('h<0.?vec3(.80,.80,.77)','h<0.?uGr'))
js.append(sub(ln(113,125),('left:-17,right:17,top:17,bottom:-17','left:-21,right:21,top:21,bottom:-21'),('4.85,0,-11.5','10,0,-12'),('4.85+x,y,-11.5+z','10+x,y,-12+z'),('mapSize.set(2048,2048)','mapSize.set(4096,4096)'))
 +"\nObject.assign(pat,{mato:pat.grama,estrada:`diffuseColor.rgb*=.78+.34*ns(vW.xz*vec2(.9,5.))*ns(vW.xz*23.)+.1*ns(vW.xz*60.);`,telhax:`diffuseColor.rgb*=.80+.20*smoothstep(0.,.22,abs(fract(vW.z/.25)-.5)*2.);`,telhay:`diffuseColor.rgb*=.80+.20*smoothstep(0.,.22,abs(fract(vW.x/.25)-.5)*2.);`});")
js.append("const nR=D.RC.length,M={},LF={},G={},uCut={value:0},uPt={value:1},uFo={value:new T.Color('#f3f1ec')},uDe={value:D.IDS.map(()=>new T.Color('#f3f1ec'))};\n"
"const DEN_=/^(branco|fach|pedraclara|laje|porcelanato|madeirapiso|cinza)$/,CHAO_=/^(porcelanato|madeirapiso|cinza)$/,GL_=`uniform float uPt;uniform vec3 uFo;uniform vec3 uDe[${D.IDS.length}];const vec4 RC[${nR}]=vec4[${nR}](${D.RC.map(q=>'vec4('+q.slice(0,4).map(v=>v.toFixed(3))+')')});const int RI[${nR}]=int[${nR}](${D.RC.map(q=>q[4])});vec4 gR=vec4(0.);float canto(){vec3 a=abs(vN);float o=1.;if(a.x<.5)o*=mix(.80,1.,smoothstep(0.,.65,min(vW.x-gR.x,gR.z-vW.x)));if(a.z<.5)o*=mix(.80,1.,smoothstep(0.,.65,min(-vW.z-gR.y,gR.w+vW.z)));if(a.y<.5)o*=mix(.82,1.,smoothstep(0.,.6,min(vW.y-.15,2.95-vW.y)));return o;}int comodo(){vec3 p=vW+vN*.09;if(p.y>2.97||p.y<.1)return -1;for(int i=0;i<${nR};i++){vec4 q=RC[i];if(p.x>q.x-.02&&p.x<q.z+.02&&-p.z>q.y-.02&&-p.z<q.w+.02){gR=q;return RI[i];}}return -1;}`;")
js.append(ln(128,136))
t=ln(137); i=t.index('const mk='); js.append(t[:i].replace(",moldura:'bdb9b2'",'')+"const mk=(k,g)=>k=='branco'&&/^(mob|deco)/.test(g)?'movel':k=='preto'&&/^esq/.test(g)?'esq':k=='fach'&&g=='frente'?'muro':k;")
js.append(ln(138,144)); js.append(" else if(p[0]=='q'){const[,y0,y1,pts]=p;m=new T.Mesh(new T.ExtrudeGeometry(new T.Shape(pts.map(a=>new T.Vector2(...a))),{depth:y1-y0,bevelEnabled:false}),mat(mk(k,g)));m.position.z=-y1}")
js.append(ln(145,147)); js.append(ln(149,151)); js.append(r"""/* morro com mata, do lado direito e nos fundos: lugar tirado da foto de satélite; altura e distância são só ilustração */
const hM=(x,y)=>{const f=(a,b,v)=>{const q=Math.max(0,Math.min(1,(v-a)/(b-a)));return q*q*(3-2*q)};return 24*f(48,105,x)*f(-75,-10,y)*(1-f(95,150,y))+9*f(50,120,y)*f(-60,0,x)};
{const g=new T.PlaneGeometry(220,220,44,44);g.rotateX(-Math.PI/2);const a=g.attributes.position;for(let i=0;i<a.count;i++){const x=a.getX(i)+50,y=30-a.getZ(i);a.setXYZ(i,x,hM(x,y)-.12-(hM(x,y)<.05?.3:0),-y)}g.computeVertexNormals();const m=new T.Mesh(g,mat('mato'));m.userData.k='mato';grp('morro').add(m);
const q=new T.IcosahedronGeometry(1,2),v=q.attributes.position;for(let i=0;i<v.count;i++){const X=v.getX(i),Y=v.getY(i),Z=v.getZ(i),f=1+.13*Math.sin(X*7+1)*Math.sin(Y*6)*Math.sin(Z*8+2);v.setXYZ(i,X*f,Y*f,Z*f)}q.computeVertexNormals();
const N=[],h=n=>{const z=Math.sin(n*127.1)*43758.5453;return z-Math.floor(z)};for(let i=0;i<1500&&N.length<620;i++){const x=-45+h(i)*175,y=-60+h(i+.37)*190;if(hM(x,y)>.9&&(x>50||y>50))N.push([x,y,2.4+h(i+.71)*2.6])}
const I=new T.InstancedMesh(q,mat('folha'),N.length),cc=new T.Color();N.forEach(([x,y,R],i)=>{o.position.set(x,hM(x,y)+R*.75,-y);o.scale.set(R,R*.95,R);o.rotation.set(0,i,0);o.updateMatrix();I.setMatrixAt(i,o.matrix);I.setColorAt(i,cc.setHSL(.27+.05*h(i+.1),.35,.62+.3*h(i+.9)))});o.rotation.set(0,0,0);I.userData.k='folha';I.raycast=()=>{};I.computeBoundingSphere();grp('morro').add(I)}""")
js.append(sub(ln(152,159),('ctl.maxDistance=60','ctl.maxDistance=80'),('4.85,1,-11.5','10,1,-12'),('maxTargetRadius=15','maxTargetRadius=20'),('const render=()=>{','const render=()=>{if(G.morro)for(const m of G.morro.children)m.visible=c.position.x<46&&c.position.z>-50;'),('c.position.z<-9','c.position.z<-12'),("new T.Vector3(v,7.9,-11.5)","new T.Vector3(v,5.2,-12)"),("new T.Vector3(9.7,3.2,-v)","new T.Vector3(20,2.6,-v)"),("new T.Vector3(9.7,v,-5)","new T.Vector3(20,v,-6)"),
 ("rotate(${Math.atan2(-d.x,-d.z)}rad)","rotate(${Math.atan2(-d.z*NX+d.x*NZ,d.x*NX+d.z*NZ)-Math.PI/2}rad)"),("const bus=","const NX=Math.sin(13.2*Math.PI/180),NZ=Math.cos(13.2*Math.PI/180),bus=")))
js.append(r"""/* ---------- visibilidade: cada grupo de peças pertence a uma etapa */
const EV_={frente:1,cam:1,var:3,vart:3,cob:3,mobv:3,decov:3,gar:3,garp:3,carro:3,pisc:4},EG=g=>EV_[g]??(+(/\d$/.exec(g)||[0])[0]);
const V=[['Vista geral',0,[26.5,11.5,12.5],[10.2,.6,-9.6]],['Rua',0,[5.2,3.1,12.5],[10.4,1.5,-6]],['Fundos',0,[20.5,9,-39],[9.4,.4,-13]],['Alto',0,[19,26,8],[10,0,-10.6]],,,['Cômodos',1,[10,35,-6.5],[10,.2,-12]]];
let fase=-1,view=0,et=4,flt='casa',names=true,measure=false;const off=new Set();
const vis=()=>{if(fase<0)cotas();raw(fase<0?99:fase);
if(fase>=0){for(const g in G){G[g].visible=PH_(g,fase);for(const m of G[g].children)m.visible=true}return}
for(const g in G)G[g].visible=!(off.has(g)||EG(g)>et||g=='prov'&&et>1||!walk&&view==2&&/^(murof|arv|morro)$/.test(g)||!walk&&flt=='com'&&/^(tb|forro|vart|gar$|arv|morro)/.test(g))};
/* ---------- fases */
const RAW=['branco','pedraclara','fach'],COR={};let RB;
const raw=f=>{for(const k of RAW)if(M[k]){COR[k]??='#'+D.M[k];const c_=f<4;uPt.value=c_?0:1;M[k].color.set(c_?'#c08a68':COR[k])}RB??=new T.MeshLambertMaterial({color:'#c08a68',clippingPlanes:planes});for(const g of['par2','tb2'])for(const m of G[g].children)if(RAW.includes(m.userData.k)){m.userData.o??=m.material;m.material=f==6||f==7?RB:m.userData.o}};
const PF={terr:0,arv:0,base1:1,par1:2,prov:2,tb1:3,esq1:4,piso1:4,forro1:4,mob1:4,deco1:4,muros:5,murof:5,frente:5,cam:5,jard:5,base2:6,par2:6,tb2:7,esq2:8,piso2:8,forro2:8,mob2:8,deco2:8,pisc:10},PH_=(g,f)=>f>=(PF[g]??9)&&!(g=='prov'&&f>5);""")
js.append(ln(194,195)); js.append("let ct=true,cl=[],ctg=[];const cm=new T.LineBasicMaterial({color:'#b3261e',depthTest:false});")
js.append(sub(ln(197,200),('c.position.z<-9','c.position.z<-12'),("||so2&&(fase==7||fase==13)",""),("sm&&fase==1&&t[0]!='*'","false"),("sm&&fase==1?t.slice(1).split(' ')[0]:t.replace('*','')","t")))
js.append(r"""let rt=[];const curto=n=>n.replace('Sala, jantar e cozinha','Sala e cozinha').replace('Banheiro da suíte','Banho suíte').replace('Banheiro social','Banho').replace('Banheiro do lazer','Banho lazer').replace('Entrada da suíte','Entrada');
const roomTags=()=>{rt.forEach(rmTag);rt=[];const sm=box.clientWidth<600;if(walk||fase>=0||!names||flt!='com')return;for(const a of D.R)if(a.e<=et&&!/^Passagem/.test(a.n)&&!(sm&&/^(Entrada|Circulação|Passarela|Serviço|Banh)/.test(a.n))){const w=a.r[2]-a.r[0]<2.2,g=mkTag(new T.Vector3((a.r[0]+a.r[2])/2,1,-(a.r[1]+a.r[3])/2),`<b>${sm||w?curto(a.n).replace(' ','<br>'):a.n}</b>${sm||w?'':dimR(a)}`);if(w){g.e.style.fontSize=sm?'10.5px':'11.5px';g.e.style.padding='2px 4px'}else if(sm)g.e.style.fontSize='12px';rt.push(g)}};""")
js.append(ln(203))
v=ln(221); js.append("/* canos e fios entram aqui quando o projeto deles existir */\nlet run=null;const pick=()=>{},LR=()=>[],near2=()=>null,lugar=()=>{},desl=()=>{};\n"+v); js.append(ln(222))
js.append(r"""const card=a=>{const e=$('card');if(!a){e.hidden=true;hl.visible=false;return}hl.visible=true;const[x0,y0,x1,y1]=a.r;hl.position.set((x0+x1)/2,.19,-(y0+y1)/2);hl.scale.set(x1-x0,.03,y1-y0);
e.innerHTML=`<b>${a.n}</b><p>${dimR(a)}, ${area(a)}</p>${a.h?`<p>Altura: ${a.h}</p>`:''}${a.p?`<p>Piso: ${a.p.toLowerCase()}</p>`:''}${a.o?`<p>${a.o}</p>`:''}`;const k=SP.findIndex(p=>p[1]>a.r[0]&&p[1]<a.r[2]&&p[2]>a.r[1]&&p[2]<a.r[3]);if(k>=0)btn(e,'Entrar aqui',()=>{pane('com');walkOn(k)});e.hidden=false};""")
js.append(ln(248,249))
js.append("const AX={x:{n:'Lado',u:new T.Vector3(1,0,0),a:.3,b:19.7,d:4.4,c:[29.5,9.5,-9],t:[7,-.5,-12],s:1,o:'x'},y:{n:'Frente',u:new T.Vector3(0,0,-1),a:.3,b:23.7,d:10.9,c:[11,8,8.5],t:[10,-.6,-12.5],s:-1,o:'z'},z:{n:'Cima',u:new T.Vector3(0,1,0),a:.4,b:4.4,d:1.55,c:[13,34,-3],t:[10,.2,-12],s:1,o:'y'}};")
js.append(ln(251,252)); js.append(ln(253))
js.append("const passa=()=>{const{ax,v}=CUT,m=[];for(const a of D.R){if(a.e>et)continue;if(ax=='x'?v>a.r[0]&&v<a.r[2]:ax=='y'?v>a.r[1]&&v<a.r[3]:v>.15&&v<2.9)m.push(curto(a.n))}return m.length>5?m.slice(0,5).join(', ')+' e mais':m.length>1?m.slice(0,-1).join(', ')+' e '+m.at(-1):m[0]||'Só a parte de fora'};")
t=ln(256,258); t=t.replace('-1.9','-.9').replace('7.9','5.2').replace('9.7','20').replace('-23','-24').replace("?23:20","?24:20").replace("?23:9.8","?24:6.1"); assert '23' not in t.replace('235',''),t; js.append(t)
js.append(ln(259,261))
js.append(r"""const VB=[],VI=[],FB=[],FI=['casa','com'],INF={casa:['1ª etapa: sala, cozinha, serviço, um quarto e 2 banheiros. Já dá para morar.','2ª etapa: entram o quarto 2 e a suíte com closet.','3ª etapa: entram a varanda, a garagem coberta e a passarela.','Casa completa, com a piscina.'],com:Array(4).fill('Casa sem o telhado. Toque em um cômodo para ver as medidas.')};
const setF=(e,f)=>{const same=e==et&&f==flt;et=e;flt=f;go(f=='com'?6:!same&&[1,2,3].includes(view)?view:0)};
let voar=false;const go=i=>{fimP(1);const w_=walk;if(walk)stopWalk(1);const p0=c.position.clone(),t0=ctl.target.clone();fase=-1;view=i;const v=V[i],k=c.aspect<1?i==6?1.12:1.5:c.aspect<1.5?1.2:1.02,t=new T.Vector3(...v[3]);cutOff();c.fov=FV();c.updateProjectionMatrix();c.position.set(...v[2]).sub(t).multiplyScalar(k).add(t);if(voar&&!w_&&!lisa){const p1=c.position.clone();c.position.copy(p0);ctl.target.copy(t0);voa(p1,t)}else{cancelAnimationFrame(anda);ctl.target.copy(t);ctl.update()}voar=true;vis();card();clearM();roomTags();press(VB,VI.indexOf(i));press($('re'),et-1);press(FB,FI.indexOf(flt));$('ri').textContent=INF[flt][et-1];hint('');draw()};""")
js.append(ln(265))
js.append(r"""[['1ª','morar'],['2ª','quartos'],['3ª','varanda'],['4ª','completa']].forEach(([t,u],i)=>{const b=btn($('re'),'',()=>setF(i+1,flt));b.innerHTML=t+'<small>'+u+'</small>';b.setAttribute('aria-label',t+' etapa, '+u)});['Pronta','Cômodos','Estrutura','Água e esgoto','Energia'].forEach((t,i)=>{const b=btn($(i<3?'rf':'rg'),t,()=>setF(et,FI[i]));FB.push(b);if(i>1)b.disabled=true});""")
js.append(ln(267))
FS=json.load(open('w/fases.json')); js.append('const FS='+json.dumps(FS['FS'],ensure_ascii=False)+',FC='+json.dumps(FS['FC'])+',FT_='+json.dumps(FS['FT'])+';')
t=ln(270); i=t.index('NP='); j=t.index("];$('ft')"); js.append(t[:i]+'NP='+json.dumps(PAG,ensure_ascii=False)+t[j+1:])
t=ln(271,272); i=t.index('t=new T.Vector3('); j=t.index(',k=c.aspect<1.45'); t=t[:i]+'t=new T.Vector3(...FT_[i])'+t[j:]
t=sub(t,("$('sb').hidden=i!=1&&i!=4;$('sq').hidden=i!=7&&i!=13;$('sc').hidden=i!=10&&i!=15;runs();sleg();",""),("hint(i==7||i==13?'Toque em um cano ou fio para ver só ele.':'')","hint('')")); js.append(t)
js.append(sub(ln(273),("[['1ª etapa: fazer agora',0,10],['Frente',10,11],['2ª etapa: andar superior',11,15],['Depois',15,16]]","[['1ª etapa: para morar',0,6],['2ª etapa: quartos',6,9],['3ª etapa: varanda e garagem',9,10],['4ª etapa: piscina',10,11]]")))
js.append("$('cb').onclick=()=>{ct=!ct;$('cb').setAttribute('aria-pressed',ct);cotas();draw()};")
js.append(ln(277,278)); js.append(sub(ln(279),("flt='casa';et=2;go(0)","flt='casa';et=4;go(0)")))
js.append(ln(280,284)); t=ln(285); i=t.index('if(!h){card()'); js.append("if(!h){card();draw();return}const x=h.point.x,y=-h.point.z;card(D.R.find(a=>a.e<=et&&x>=a.r[0]-.02&&x<=a.r[2]+.02&&y>=a.r[1]-.02&&y<=a.r[3]+.02));draw()};")
js.append(ln(286,290)); js.append("const mc=$('mp').getContext('2d');let mk_=0;")
t=ln(292); i=t.index("g.fillStyle='#8b8378'"); t=t[:i]+"g.fillStyle='#8b8378';for(const[a,b,d,e_]of[[1.5,5,7,19.85],...(et>1?[[6.65,14.9,16.95,19.85]]:[]),[16.35,10.5,20,12.65]])g.fillRect(X(a),Y(e_),(d-a)*k,(e_-b)*k);"
js.append(t.replace('5.4:7.4','4.2:6').replace('9.7*k','20*k').replace('23*k','24*k').replace('Y(23)','Y(24)'))
js.append("for(const a of D.R)if(a.e<=et){const[r0,s0,r1,s1]=a.r;g.fillStyle=walk.x>=r0&&walk.x<=r1&&walk.y>=s0&&walk.y<=s1?'#f2c79b':a.n=='Piscina'?'#9fd4e6':'#fff';g.fillRect(X(r0),Y(s1),(r1-r0)*k,(s1-s0)*k)}")
js.append(ln(294)); js.append(sub(ln(295),('/9.7,','/20,'),("lv=walk.z>2.6,z=lv?3.35:y>16.5?-1.4:.35","z=.15")))
js.append(ln(296,300))
js.append("const SP=[['Sala',5.6,6.0,.15,.95,0],['Cozinha',3.0,12.3,.15,2.75,0],['Serviço',3.3,13.4,.15,.6,0],['Quarto 1',4.0,16.7,.15,.75,0],['Banheiro social',6.1,17.2,.15,.45,0],['Quarto 2',7.5,16.7,.15,-.75,0],['Suíte',13.9,15.6,.15,-.75,0],['Closet',12.1,16.7,.15,-.15,0],['Banheiro da suíte',11.2,17.2,.15,.45,0],['Corredor',4.4,15.6,.15,-1.57,0],['Entrada',5.85,1.2,.03,0,1],['Varanda',9.4,6.6,.15,.25,1],['Pátio e piscina',15.3,13.6,0,2.3,1],['Garagem',16.0,2.0,.03,-.4,1],['Depósito',17.0,11.6,.15,-1.2,1],['Jardim dos fundos',3.0,22.4,0,-2.0,1]];")
js.append(ln(302,309))
js.append(sub(ln(310),("const walkOn=i=>{fase=-1;","const walkOn=i=>{fase=-1;if(EG_(i)>et)et=4;"))); js.append("const EG_=i=>{const p=SP[i],a=D.R.find(a=>p[1]>a.r[0]&&p[1]<a.r[2]&&p[2]>a.r[1]&&p[2]<a.r[3]);return a?a.e:i>9?4:1};")
TS=[["Casa térrea em L, em um lote de 20 por 24 metros. A rua fica ao norte.",[27,-13,9.5],[21,-16,8],[10.5,8,1],[10,8,1.2]],
["Sala de estar, com a TV na parede sem janela, longe do reflexo.",[6.5,5.6,1.85],[6.5,6.6,1.8],[2.2,6.8,1.1],[2.2,7.4,1.1],1],
["Jantar e cozinha com ilha, no mesmo ambiente. A despensa é o armário alto.",[6.4,6.6,1.9],[6.5,7.4,1.85],[2.6,11.4,1.1],[2.2,11.2,1.1],1],
["Quarto 1: já entra na 1ª etapa.",[4.65,16.5,1.85],[4.3,16.5,1.85],[2.2,18.6,.9],[2.4,18.9,.9],1],
["Suíte, no canto mais reservado da casa.",[13.7,15.3,1.85],[13.8,15.6,1.8],[16.2,18.6,.9],[16.4,18,.9],1],
["Closet com armário de 3,30 m.",[12.0,16.5,1.85],[12.1,16.6,1.8],[12.9,19.4,1.1],[13.0,19,1.1],1],
["Varanda de 27 m², ligada à sala por uma porta de vidro de 3,40 m.",[10.9,5.9,1.9],[10.9,7,1.85],[7.6,11.6,1.2],[8,12.6,1.2],1],
["Pátio com a piscina futura, protegido da rua pelo cobogó.",[16.1,13.9,2.3],[15.6,14.2,2.2],[10.5,7.5,.4],[10.5,8.5,.4],1],
["Garagem coberta e depósito, com passarela até a casa.",[14.5,-3.4,3.0],[17.9,-4.4,2.8],[17.6,8,1.0],[18,9,1.0]],
["Os quartos dão para o jardim dos fundos, longe da rua.",[18.5,23.6,3.0],[15.5,23.7,2.7],[8,19.4,1.1],[6,19.4,1.1],1],
["O lote inteiro, com espaço para um segundo carro na frente.",[25,-8,22],[21,-12,24],[10,11.5,0],[10,11.5,0]]]
js.append('let tour=null;const TS='+json.dumps(TS,ensure_ascii=False)+',V_=p=>new T.Vector3(p[0],p[2],-p[1]);')
js.append(sub(ln(323,328),("flt!='casa'||et!=2","flt!='casa'||et!=4"),("et=2;flt='casa'","et=4;flt='casa'"),("m=q[1][2]<1.7||q[1][1]<0||q[1][1]>16","m=!q[5]")))
js.append(sub(ln(329),("'Embaixo'","'Dentro'"),("'Em cima'","'Fora'"))); js.append(ln(330,338))
js.append(sub(ln(339),('As luzes estão nos pontos do projeto elétrico.','As luzes são só para dar ideia. Os pontos certos vêm com o projeto elétrico.'))); js.append(ln(340,344))
js.append("const LP=[[3.3,6.7,2.6,1],[4.9,8.75,1.7,1],[3.6,10.9,1.8,1],[2.7,13.9,2.6,1],[6,13.9,2.6,1],[3.3,17.6,2.6,1],[5.7,17.6,2.6,1],[4.4,15.6,2.6,1],[8.2,17.6,2.6,2],[10.8,17.6,2.6,2],[15,17,2.6,2],[12.2,17.8,2.6,2],[9.6,15.6,2.6,2],[8.45,8.3,1.7,3],[9.1,11.8,1.7,3],[13.2,5.7,2.2,3],[18.1,7.7,2.4,3],[3.5,.6,1.5,1],[8.6,.6,1.5,1],[13.4,.6,1.5,1],[13.1,10,.35,4]],LU=[];let noite=false;")
js.append(sub(ln(346),("const cima=et==2,L_=LP.filter(p=>cima||p[2]<4.5)","const L_=LP.filter(p=>p[3]<=et)"),("p[2]>4.6?7:9","9")))
js.append(ln(347,348)); js.append(sub(ln(349),('casa-v25.png','ronaldo-home.png'))); js.append(ln(350,354))
t=ln(355); P=json.loads(t[t.index('PAL=')+4:t.index('],SUP=')+1])
for p in P:
    q=p[2]; p[2]=dict(fora=q['fora'],frente=q['frente'],moldura={'bdb9b2':'4a4d4f'}.get(q['moldura'],q['moldura']),esq=q['esq'],porta=q['porta'],muro=q['muro'],sala=q['sala'],painel=q['painel'],q1=q['qb'],bs=q['bs'],serv=q['serv'],be=q['bs'],circ=q['circ'],q2=q['d2'],sui=q['master'],clo=q['clo'],bb=q['bb'],dep=q['serv'])
P[1][1]='Quente e discreta. Esconde a poeira da rua de terra.'
SUP=[['fora','Paredes de fora'],['frente','Parede da frente'],['moldura','Beirais e calhas'],['esq','Portas de vidro e janelas'],['porta','Portas de madeira'],['muro','Muros']]
DEN=[['sala','Sala, jantar e cozinha'],['painel','Painel da TV'],['q1','Quarto 1'],['bs','Banheiro social'],['serv','Serviço'],['circ','Circulação'],['q2','Quarto 2'],['sui','Suíte'],['clo','Closet'],['bb','Banheiro da suíte'],['be','Banheiro do lazer'],['dep','Depósito']]
js.append('const PAL='+json.dumps(P,ensure_ascii=False)+',SUP='+json.dumps(SUP,ensure_ascii=False)+',DEN='+json.dumps(DEN,ensure_ascii=False)+t[t.index(',EXT='):])
js.append(ln(356,358)); js.append(sub(ln(359),("DEN.forEach(([k],i)=>uDe.value[i].set('#'+CS[k]))","D.IDS.forEach((k,i)=>uDe.value[i].set('#'+CS[k]))"),('casa-cores','ronaldo-cores'),("mat('cano').color.set('#'+CS.fora);","")))
js.append("const see=k=>{const d=DEN.some(x=>x[0]==k);if(d){et=4;if(flt!='com'||fase>=0||walk){flt='com';go(6)}}else if(flt!='casa'||view){et=4;flt='casa';go(0)}};")
js.append(sub(ln(361,366),('casa-cores','ronaldo-cores'))); js.append(ln(367))
js.append(r"""lyb('Nomes dos cômodos',true,v=>{names=v;roomTags()});const lb=n=>[...$('ly').querySelectorAll('button')].find(b=>b.textContent==n),DC=['deco1','deco2','decov'],MO=['mob1','mob2','mobv'];
[['Decoração',DC],['Móveis',[...MO,...DC]],['Telhado',['tb1','tb2','vart','gar']],['Forro',['forro1','forro2']],['Muros e portões',['muros','murof','frente']],['Cobogó',['cob']],['Carro',['carro']],['Jardim e árvores',['jard','arv']],['Morro',['morro']],['Piscina futura',['pisc']]].forEach(([n,g])=>lyb(n,true,v=>{g.forEach(x=>v?off.delete(x):off.add(x));if(n[1]=='ó')lb('Decoração').setAttribute('aria-pressed',v);if(n[0]=='D'&&v){MO.forEach(x=>off.delete(x));lb('Móveis').setAttribute('aria-pressed',true)}if(n[0]=='D'||n[1]=='ó')$('db').setAttribute('aria-pressed',v)}));""")
t=ln(369); i=t.index('window.__t='); js.append(t[:i]+"window.__t={cutOn,cutOff,passeio,cena,setN,nivel,tap,setF,press,get CUT(){return CUT},get tour(){return tour},get vis_(){return G},ctl,draw,go,goF,pane,walkOn,start,ground,hit,SP,FS,TS,D,setC:(k,h)=>set(k,h),pal:i=>$('pl').children[i].click(),get walk(){return walk},set yaw(v){yaw=v},c,keys};")
js.append(ln(370,371))
out='\n'.join([head,body,cad,*js]); open('site/index.html','w').write(out)
for w in('V25','my-home','9,70','14 pilares','casa-cores'): assert w not in out,w
