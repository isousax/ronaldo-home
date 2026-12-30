import {createRequire} from 'module';const {chromium}=createRequire('/opt/node22/lib/node_modules/')('playwright');
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:390,height:800},reducedMotion:'reduce',hasTouch:true,isMobile:true});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()=='error'&&console.log(m.text()));
await p.goto('http://127.0.0.1:8123/');await p.waitForFunction('window.__t',{timeout:30000});
for(const et of[4])for(const f of['agua','luz','est']){const r=await p.evaluate(([et,f])=>{try{__t.setF(et,f)}catch(x){return[f+' '+x.message]};const L=__t.LR();let e=[],ar=[];for(const r of L){try{__t.pick(r);const t=document.getElementById('rc').innerText;if(/undefined|NaN|@/.test(t))e.push(r.n+': '+t.slice(0,200));if(r.m=='arcu')ar.push(t.replace(/\n/g,' ').slice(0,260))}catch(x){e.push(r.n+' '+x.message)}}return[f,L.length,e,ar[0]]},[et,f]);console.log(JSON.stringify(r))}
const nav=k=>p.evaluate(k=>document.querySelector(`#nav button[data-p="${k}"]`).click(),k);
await nav('com');await p.selectOption('#wq','12');await p.waitForTimeout(600);await p.screenshot({path:'w/m1.png'});
await nav('obra');await p.waitForTimeout(500);await p.screenshot({path:'w/m2.png'});
console.log(await p.evaluate(()=>[...document.querySelectorAll('#nav button')].map(b=>b.dataset.p).join()));
await nav('cad').catch(()=>{});await p.waitForTimeout(1200);console.log(await p.evaluate(()=>[...document.images].filter(i=>/folha/.test(i.src)).length));await p.screenshot({path:'w/m3.png'});await b.close();
