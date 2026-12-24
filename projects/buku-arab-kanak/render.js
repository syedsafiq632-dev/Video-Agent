const {chromium}=require('playwright'),path=require('path');
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:560,height:794}});
await p.goto('file://'+path.resolve(__dirname,'buku.html'));await p.evaluate(()=>document.fonts.ready);
const bad=await p.evaluate(()=>{for(const e of document.querySelectorAll('.ar,.ru')){let s=parseFloat(getComputedStyle(e).fontSize);while(e.scrollWidth>e.parentElement.clientWidth-8&&s>7){s-=.5;e.style.fontSize=s+'px'}}
return [...document.querySelectorAll('section')].map((s,i)=>{const r=s.getBoundingClientRect();return [...s.querySelectorAll('.say,.grid,.toc,.cv,.cert,.own,.match')].some(e=>e.getBoundingClientRect().bottom>r.bottom-6)?i+1:0}).filter(x=>x)});
await p.pdf({path:path.resolve(__dirname,'Buku-Bahasa-Arab-Kanak-kanak-A5.pdf'),preferCSSPageSize:true,printBackground:true});await b.close();console.log('melimpah:',bad)})();
