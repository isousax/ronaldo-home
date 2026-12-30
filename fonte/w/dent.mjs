import {createRequire} from 'module';const {chromium}=createRequire('/opt/node22/lib/node_modules/')('playwright');
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:1100,height:760},reducedMotion:'reduce'});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()=='error'&&console.log(m.text()));
await p.goto('http://127.0.0.1:8123/');await p.waitForFunction('window.__t',{timeout:30000});
const st=()=>p.evaluate(()=>['par1','par2','tb1','tb2','mob1','mob2','var','frente','sap1','pil1','ele1','inst1','pisc'].map(g=>g+(__t.G[g].visible&&__t.G[g].children.some(m=>m.visible)?1:0)).join(' ')+' | '+[...document.querySelectorAll('#we button')].map(b=>b.getAttribute('aria-pressed')=='true'?1:0).join('')+' sel '+document.getElementById('wq').value+' walk '+(__t.walk?[__t.walk.x.toFixed(1),__t.walk.y.toFixed(1),__t.walk.z.toFixed(2)]:'-'));
const nav=k=>p.evaluate(k=>document.querySelector(`#nav button[data-p="${k}"]`).click(),k),we=i=>p.evaluate(i=>document.querySelectorAll('#we button')[i].click(),i),sel=i=>p.selectOption('#wq',String(i));
await nav('com');console.log('abre',await st());for(let i=0;i<4;i++){await we(i);console.log('etapa',i+1,await st())}
for(const f of[0,2,3,4,7,10,12,15]){await sel(f);await p.waitForTimeout(500);console.log('fase',f+1,await st());if([2,4,7,12].includes(f))await p.screenshot({path:`w/d-in${f}.png`})}
await p.evaluate(()=>[...document.querySelectorAll('#wk button')].find(b=>b.textContent=='Suíte').click());console.log('suite na 16',await st());
await sel(4);await p.evaluate(()=>[...document.querySelectorAll('#wk button')].find(b=>b.textContent=='Suíte').click());console.log('suite vindo da fase 5',await st());
await sel(7);await nav('obra');console.log('obra',await st(),await p.evaluate(()=>document.getElementById('ft').innerText.slice(0,60)));await p.evaluate(()=>__t.goF(4));await nav('com');console.log('por dentro vindo da obra f5',await st());await nav('ver');console.log('casa',await st());await b.close();
