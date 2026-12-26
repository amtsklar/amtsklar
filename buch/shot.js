// node shot.js cover <svg> <jpg> | pdf <html> <pdf> | bilder <svg-ordner> <png-ordner>
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const [,,m,i,o]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:m==='bilder'?{width:1200,height:900}:{width:1600,height:2560}});
if(m==='cover'){await p.setContent('<style>body{margin:0}svg{display:block}</style>'+fs.readFileSync(i,'utf8'));await p.screenshot({path:o,type:'jpeg',quality:90});}
else if(m==='bilder'){fs.mkdirSync(o,{recursive:true});for(const f of fs.readdirSync(i).filter(x=>x.endsWith('.svg'))){await p.setContent('<style>body{margin:0}svg{display:block}</style>'+fs.readFileSync(path.join(i,f),'utf8'));await p.screenshot({path:path.join(o,f.replace('.svg','.png'))});}}
else{await p.goto('file://'+path.resolve(i));await p.pdf({path:o,preferCSSPageSize:true,printBackground:true,displayHeaderFooter:false,tagged:true,outline:true});}
await b.close();})();
