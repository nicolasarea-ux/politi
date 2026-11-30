// node prev.js guion.json out_prefix  -> capturas a mitad de cada segmento (timeline sintética 0.38 s/palabra)
const { chromium } = require('playwright');const fs=require('fs');
(async()=>{const g=JSON.parse(fs.readFileSync(process.argv[2]));let t=0.3;const segs=[];
 for(const s of g.scenes[0].segments){const ws=s.text.split(' ');const t0=t;const words=ws.map((w,i)=>({w,t0:t0+i*0.38,t1:t0+(i+1)*0.38}));t+=ws.length*0.38;
  const show=s.show.map(e=>{const o={...e};o.t=words[Math.min(o.at||0,words.length-1)].t0-(o.at?0:0.3);delete o.at;return o});segs.push({t0,t1:t,words,show,hide:[],hideAt:t0-0.3})}
 const tl={estilo:g.estilo,duration:t+0.5,scenes:[{segments:segs}],fechaTxt:g.fechaTxt};
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 await p.goto('file:///home/claude/politi/engine/fmt.html');await p.evaluate(d=>init(d),tl);await p.evaluate(()=>document.fonts.ready);
 let i=0;for(const s of segs){const tt=s.t0+(s.t1-s.t0)*0.7;await p.evaluate(x=>render(x),tt);await p.screenshot({path:`${process.argv[3]}_${String(i++).padStart(2,'0')}.png`})}
 await b.close()})();
