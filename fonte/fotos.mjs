import {createRequire} from 'module';const {chromium}=createRequire('/opt/node22/lib/node_modules/')('playwright');
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:1500,height:900},reducedMotion:'reduce'});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://127.0.0.1:8123/');await p.waitForFunction('window.__t',{timeout:30000});
await p.addStyleTag({content:'#ctl,#tl,#mp,#hint,#card,#rc,.nt #tags{display:none!important}#stage{grid-template-columns:1fr!important}'});await p.evaluate(()=>dispatchEvent(new Event('resize')));
const fa=(px,pz,tx,tz,ty)=>new Function(`__t.pane('ver');__t.setF(4,'casa');__t.go(0);for(const g of['muros','murof','frente','arv','morro','jard','carro','cob'])__t.G[g].visible=false;__t.ctl.maxDistance=400;__t.c.fov=7;__t.c.updateProjectionMatrix();__t.ctl.target.set(${tx},${ty??1.9},${tz});__t.c.position.set(${px},7,${pz});__t.ctl.update();__t.draw()`);
const A={geral:[()=>{__t.setF(4,'casa')}],rua:[()=>__t.go(1)],alto:[()=>__t.go(3)],est:[()=>__t.setF(4,'est')],agua:[()=>__t.setF(4,'agua')],luz:[()=>__t.setF(4,'luz')],coz:[()=>{__t.pane('com');__t.walkOn(0)}],coz2:[()=>{__t.walkOn(1)}],ff:[fa(10,150,10,-5)],fb:[fa(10,-170,10,-20)],fe:[fa(-150,-12,1,-12)],fd:[fa(170,-12,17,-12)]};
for(const i of[1,2,3,4])A['s'+i]=[new Function(`__t.pane('ver');__t.go(0);__t.setF(${i},'casa')`)];for(let i=0;i<16;i++)A['o'+i]=[new Function(`__t.pane('obra');__t.goF(${i})`)];
for(const q of process.argv[2].split(',')){const nt=!/^(est|agua|luz)$/.test(q);await p.evaluate(n=>document.body.classList.toggle('nt',n),nt);await p.evaluate(A[q][0]);await p.waitForTimeout(500);await p.screenshot({path:`w/p-${q}.jpg`,type:'jpeg',quality:88,timeout:60000})}
await b.close();
