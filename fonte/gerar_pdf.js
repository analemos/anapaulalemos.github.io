const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.emulateMedia({media:'print'});await p.setViewportSize({width:794,height:1123});await p.goto('file://'+process.argv[2],{waitUntil:'networkidle'});
await p.pdf({path:process.argv[3],format:'A4',printBackground:true,margin:{top:0,bottom:0,left:0,right:0}});
// overflow check
const o=await p.evaluate(()=>[...document.querySelectorAll('.main,.side')].map(e=>({c:e.className,sh:e.scrollHeight,ch:e.clientHeight,last:(()=>{const r=e.getBoundingClientRect();let m=0;e.querySelectorAll('*').forEach(x=>{m=Math.max(m,x.getBoundingClientRect().bottom)});return Math.round(m-r.top)+'/'+Math.round(r.height)})()})));
console.log(JSON.stringify(o));await b.close();})();
