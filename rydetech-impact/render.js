const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/anim.html');fs.mkdirSync('frames',{recursive:true});
for(let i=0;i<120;i++){await p.evaluate(t=>render(t),i/30);await p.locator('#c').screenshot({path:`frames/f${String(i).padStart(3,'0')}.png`});}
await b.close();})();
