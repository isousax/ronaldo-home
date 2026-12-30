import {createRequire} from 'module';const {chromium}=createRequire('/opt/node22/lib/node_modules/')('playwright');
const quais=(process.argv[2]||'').split(',');
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const mob=process.argv[3]=='m';const p=await b.newPage({viewport:mob?{width:390,height:800}:{width:1360,height:800},reducedMotion:'reduce'});p.on('console',m=>/error|warn/.test(m.type())&&!/GPU stall|GL Driver/.test(m.text())&&console.log(m.type(),m.text().slice(0,400)));p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://127.0.0.1:8123/');await p.waitForFunction('window.__t',{timeout:30000});
const A={geral:()=>{},rua:()=>__t.go(1),fundos:()=>__t.go(2),alto:()=>__t.go(3),com:()=>__t.setF(4,'com'),plat:()=>{__t.setF(4,'casa');__t.telhado(1)},e1:()=>{__t.telhado(0);__t.setF(1,'casa')},cortex:()=>{__t.setF(4,'casa');__t.cutOn('x')},cortey:()=>__t.cutOn('y'),cortez:()=>__t.cutOn('z'),noite:()=>{__t.cutOff();__t.setN(true)},dia:()=>__t.setN(false)};
for(let i=0;i<11;i++)A['f'+i]=new Function(`__t.pane('obra');__t.goF(${i})`);for(let i=0;i<16;i++)A['w'+i]=new Function(`__t.pane('com');__t.walkOn(${i})`);for(let i=0;i<11;i++)A['t'+i]=new Function(`__t.passeio(${i});document.getElementById('t1').click()`);
for(let i=1;i<5;i++)A['s'+i]=new Function(`document.querySelectorAll('#ck').length;__t.go(0);__t.setF(${i},'casa')`);A.cor=()=>__t.pane('cor');A.cad=()=>__t.pane('cad');
for(const q of quais){await p.evaluate(A[q]);await p.waitForTimeout(700);await p.screenshot({path:`w/${mob?'m':'d'}-${q}.png`,timeout:60000})}
await b.close();
