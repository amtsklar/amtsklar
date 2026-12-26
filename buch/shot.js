// node shot.js cover <svg> <jpg> | pdf <html> <pdf> | bilder <svg-ordner> <png-ordner>
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
// Teilt den Text in Blöcke, die auf einer neuen Seite beginnen, und setzt Blöcke etwas enger, deren letzte Seite sonst fast leer wäre
async function umbruch(p,o){
  const n=await p.evaluate(()=>{let b=null,k=0;const vor=e=>e.previousElementSibling;
    for(const e of [...document.body.children]){
      if(e.matches('.cover,nav,header,section.footnotes')){b=null;continue}
      const art=e.matches('h2')&&/^\d+\. /.test(e.textContent)&&e.nextElementSibling?.querySelector(':scope>img');
      const serie=e.matches('h2[id^="der-stuhl"],h2[id^="the-driveway"]')&&!(b&&b.children.length===1&&b.firstElementChild.matches('h1'));
      if(e.matches('h1')||art||serie||!b){b=document.createElement('div');b.className='block';b.dataset.k=k++;e.before(b)}
      b.append(e)}
    return k});
  const {execFileSync}=require('child_process');const t=o+'.probe.pdf';
  const st=await p.addStyleTag({content:' '});
  const mess=async k=>{await st.evaluate((e,k)=>{e.textContent=`body>*{display:none!important}body>.block[data-k="${k}"]{display:block!important;break-before:auto}`},k);
    await p.pdf({path:t,preferCSSPageSize:true});
    const s=execFileSync('pdftotext',['-bbox-layout',t,'-'],{encoding:'utf8',maxBuffer:1e8}).split('<page ').slice(1);
    const ys=[...s[s.length-1].matchAll(/<line [^>]*yMax="([\d.]+)"/g)].map(m=>+m[1]).filter(y=>y<545);
    return {n:s.length,voll:Math.max(0,...ys)}};
  // Kästen, die samt Überschrift und Einleitung nicht auf eine Seite passen, dürfen sich von der Einleitung lösen, werden selbst aber nicht zerschnitten
  await p.setViewportSize({width:431,height:650});await p.emulateMedia({media:'print'});
  await p.evaluate(()=>{for(const e of document.querySelectorAll('.block>table,.block>blockquote,.block>ul,.block>ol')){
    let v=e.previousElementSibling,oben=v;while(oben&&oben.previousElementSibling&&oben.previousElementSibling.matches('h2,p:has(>img)'))oben=oben.previousElementSibling;
    if(v&&v.matches('p')&&e.getBoundingClientRect().bottom-oben.getBoundingClientRect().top>500)v.classList.add('frei')}});
  const gut=x=>x.n<2||x.voll>=200;const setz=(k,c)=>p.evaluate(([k,c])=>{document.querySelector(`.block[data-k="${k}"]`).className=('block '+c).trim()},[k,c]);
  for(let k=0;k<n;k++){let a=await mess(k);if(gut(a))continue;let best=['',a];
    for(const c of ['eng1','eng2','weit1','eng3','weit2']){await setz(k,c);const b=await mess(k);if(gut(b)){best=[c,b];break}if(b.voll>best[1].voll)best=[c,b]}
    await setz(k,best[0]);if(!gut(best[1]))console.log('Rest bleibt: Block',k,best)}
  await st.evaluate(e=>e.remove());fs.unlinkSync(t)}
(async()=>{const [,,m,i,o]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:m==='bilder'?{width:1200,height:900}:{width:1600,height:2560}});
if(m==='cover'){await p.setContent('<style>body{margin:0}svg{display:block}</style>'+fs.readFileSync(i,'utf8'));await p.screenshot({path:o,type:'jpeg',quality:90});}
else if(m==='bilder'){fs.mkdirSync(o,{recursive:true});for(const f of fs.readdirSync(i).filter(x=>x.endsWith('.svg'))){await p.setContent('<style>body{margin:0}svg{display:block}</style>'+fs.readFileSync(path.join(i,f),'utf8'));await p.screenshot({path:path.join(o,f.replace('.svg','.png'))});}}
else{await p.goto('file://'+path.resolve(i));await umbruch(p,o);await p.pdf({path:o,preferCSSPageSize:true,printBackground:true,displayHeaderFooter:false,tagged:true,outline:true});}
await b.close();})();
