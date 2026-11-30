window.__box=()=>document.querySelector('[aria-label="Escribe lo que te gustaría decir"]');
window.__ins=i=>{const b=__box();b.focus();document.execCommand('insertText',false,__T[i]);return 1};
window.__op=n=>new Promise(r=>{const q=indexedDB.open(n);q.onsuccess=()=>r(q.result)});
window.__all=async()=>{const db=await __op('local-cache');return await new Promise(r=>{const q=db.transaction('assets').objectStore('assets').getAll();q.onsuccess=()=>r(q.result)})};
window.__nz=s=>s.normalize('NFC').replace(/[¿?¡!:«»"]/g,'').replace(/\s+/g,' ').trim();
window.__find=async(i)=>{const p=__nz(__T[i]).slice(0,16);const a=await __all();return a.filter(x=>x.fileName&&__nz(x.fileName).startsWith(p)&&x.blob&&/audio/.test(x.blob.type)&&x.blob.size<1.5e6)};
window.__get=async(i)=>{const m=await __find(i);if(!m.length)return 0;const b=m[m.length-1].blob;const buf=new Uint8Array(await b.arrayBuffer());let s='';for(let k=0;k<buf.length;k+=32768)s+=String.fromCharCode.apply(null,buf.subarray(k,k+32768));__R[i]=btoa(s);return __R[i].length};
window.__wait=async(i,ms)=>{const t=Date.now();while(Date.now()-t<ms){const n=await __get(i);if(n)return n;await new Promise(r=>setTimeout(r,1500))}return 0};
