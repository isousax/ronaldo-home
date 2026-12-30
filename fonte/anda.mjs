import {createRequire} from 'module';const {chromium}=createRequire('/opt/node22/lib/node_modules/')('playwright');
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:1360,height:800},reducedMotion:'reduce'});p.on('console',m=>/error|warn/.test(m.type())&&!/GPU stall|GL Driver/.test(m.text())&&console.log(m.type(),m.text().slice(0,300)));p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://127.0.0.1:8123/');await p.waitForFunction('window.__t');await p.evaluate(()=>__t.walkOn(10));
console.log(await p.evaluate(()=>{const st=.1,k=(x,y)=>Math.round(x/st)+','+Math.round(y/st),s=[[5.8,1.2,.05]],v=new Set();while(s.length&&v.size<60000){const[x,y,z]=s.pop();if(v.has(k(x,y)))continue;v.add(k(x,y));for(const[a,b]of[[st,0],[-st,0],[0,st],[0,-st]]){const X=Math.round((x+a)*10)/10,Y=Math.round((y+b)*10)/10;if(X<0||X>20||Y<0||Y>24||v.has(k(X,Y)))continue;const g=__t.ground(X,Y,z);if(g<-1||__t.hit(X,Y,z))continue;s.push([X,Y,g])}}
const perto=(x,y)=>{for(let i=-4;i<5;i++)for(let j=-4;j<5;j++)if(v.has(k(x+i*st,y+j*st)))return 1;return 0};
return JSON.stringify({n:v.size,pontos:__t.SP.filter(q=>!perto(q[1],q[2])).map(q=>q[0]),amb:__t.D.R.filter(q=>{for(let x=q.r[0]+.3;x<q.r[2];x+=.1)for(let y=q.r[1]+.3;y<q.r[3];y+=.1)if(v.has(k(x,y)))return 0;return 1}).map(q=>q.n),dentroParede:__t.SP.filter(q=>__t.hit(q[1],q[2],q[3])).map(q=>q[0])})}));
await b.close();
