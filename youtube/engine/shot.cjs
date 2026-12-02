// usage: node shot.cjs stills name:t name:t ...   |   node shot.cjs render name [fps]
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs');
(async()=>{const a=process.argv.slice(2);
 const b=await chromium.launch({args:['--allow-file-access-from-files','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:1});
 p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>{if(m.type()==='error')console.log('CONSOLE',m.text())});
 await p.goto('file:///home/claude/dlf/v2/world.html');await p.waitForFunction(()=>window.ready,null,{timeout:120000});
 if(a[0]=='stills'){for(const s of a.slice(1)){const [n,t]=s.split(':');await p.evaluate(([n,t])=>window.setShot(n,t,1),[n,parseFloat(t)]);
   await p.screenshot({path:`/home/claude/dlf/v2/st_${n}_${t}.jpg`,type:'jpeg',quality:90})}}
 else{const n=a[1],fps=parseInt(a[2]||'30');const dur=await p.evaluate(n=>window.durs[n],n);const dir=`/home/claude/dlf/v2/frames/${n}`;fs.mkdirSync(dir,{recursive:true});
   const N=Math.round(dur*fps);for(let i=0;i<N;i++){await p.evaluate(([n,t,i])=>window.setShot(n,t,i),[n,i/fps,i]);await p.screenshot({path:`${dir}/f${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:93})}
   console.log(n,N,'frames')}
 await b.close()})();
