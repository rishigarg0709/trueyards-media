// node gshot.cjs <jobs.json>   jobs: [{out, scene, dur, p, alpha, still}] ; renders frames then encodes per job
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'),{execFileSync}=require('child_process');
(async()=>{const jobs=JSON.parse(fs.readFileSync(process.argv[2]));
 const b=await chromium.launch({args:['--allow-file-access-from-files']});const pg=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:2});
 pg.on('pageerror',e=>console.log('ERR',e.message));
 await pg.goto('file:///home/claude/dlf/v3/gfx.html');await pg.waitForFunction(()=>window.ready);await pg.evaluate(()=>document.fonts.ready);
 for(const j of jobs){
  if(j.still!==undefined){await pg.evaluate(([n,t,p])=>window.setScene(n,t,p),[j.scene,j.still,j.p]);await pg.screenshot(j.alpha?{path:j.out,type:'png',omitBackground:true}:{path:j.out,type:'jpeg',quality:90});continue}
  if(fs.existsSync(j.out)&&!j.force){continue}
  const dir=`/home/claude/dlf/v3/fr/${j.name}`;fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir,{recursive:true});
  const N=Math.round(j.dur*30);
  for(let i=0;i<N;i++){await pg.evaluate(([n,t,p])=>window.setScene(n,t,p),[j.scene,i/30,{...j.p,dur:j.dur}]);
   await pg.screenshot({path:`${dir}/f${String(i).padStart(5,'0')}.${j.alpha?'png':'jpg'}`,type:j.alpha?'png':'jpeg',quality:j.alpha?undefined:93,omitBackground:!!j.alpha})}
  const tmp=j.out.replace(/\.(mp4|mov)$/,'.tmp.$1');
  if(j.alpha&&j.base) execFileSync('ffmpeg',['-v','error','-y','-i',j.base,'-framerate','30','-i',`${dir}/f%05d.png`,'-filter_complex','[0:v][1:v]overlay=0:0:eof_action=pass,format=yuv420p','-an','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r','30',tmp]);
  else if(j.alpha) execFileSync('ffmpeg',['-v','error','-y','-framerate','30','-i',`${dir}/f%05d.png`,'-c:v','qtrle',tmp]);
  else execFileSync('ffmpeg',['-v','error','-y','-framerate','30','-i',`${dir}/f%05d.jpg`,'-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r','30',tmp]);
  fs.renameSync(tmp,j.out);fs.rmSync(dir,{recursive:true,force:true});console.log('done',j.name,N)}
 await b.close()})();
